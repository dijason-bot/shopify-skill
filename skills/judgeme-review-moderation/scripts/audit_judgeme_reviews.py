#!/usr/bin/env python3
"""
通用 Judge.me Reviews 每日增量风控与 SEO/GEO 影响审核脚本（只读 · 零第三方依赖 · 凭据零日志泄露）。
环境变量或 --env 文件需提供：JUDGEME_SHOP_DOMAIN、JUDGEME_API_TOKEN。
"""

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from typing import Any, Dict, List, Optional, Tuple

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(SCRIPT_DIR)
DEFAULT_RULES = os.path.join(SKILL_DIR, "config", "moderation_rules.example.json")
API_BASE = "https://api.judge.me/api/v1/reviews"


def load_env_file(path: Optional[str]) -> Dict[str, str]:
    env: Dict[str, str] = {}
    if not path or not os.path.exists(path):
        return env
    with open(path, "r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            if k:
                env[k] = v
    return env


def get_credentials(env_path: Optional[str]) -> Tuple[str, str]:
    file_env = load_env_file(env_path)
    domain = os.environ.get("JUDGEME_SHOP_DOMAIN") or file_env.get("JUDGEME_SHOP_DOMAIN", "")
    token = os.environ.get("JUDGEME_API_TOKEN") or file_env.get("JUDGEME_API_TOKEN", "")
    if not domain or not token or "PASTE_YOUR" in token:
        raise RuntimeError("未检测到有效的 JUDGEME_SHOP_DOMAIN / JUDGEME_API_TOKEN 环境变量或 .env 配置。")
    return domain, token


def load_state(state_path: str) -> Dict[str, Any]:
    if not os.path.exists(state_path):
        return {}
    try:
        with open(state_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return {}


def save_state(state_path: str, state: Dict[str, Any]) -> None:
    os.makedirs(os.path.dirname(state_path), exist_ok=True)
    tmp = state_path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)
    os.replace(tmp, state_path)


def parse_iso_utc(ts: str) -> Optional[dt.datetime]:
    if not ts:
        return None
    try:
        clean = ts.replace("Z", "+00:00")
        parsed = dt.datetime.fromisoformat(clean)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=dt.timezone.utc)
        return parsed.astimezone(dt.timezone.utc)
    except ValueError:
        return None


def is_hidden_or_moderated(rev: Dict[str, Any]) -> bool:
    if rev.get("hidden") is True or rev.get("published") is False:
        return True
    curated = str(rev.get("curated") or "").lower().strip()
    return curated in ("spam", "hidden", "archived", "not-curated")


def is_verified_buyer(rev: Dict[str, Any]) -> bool:
    v = str(rev.get("verified") or "").lower().strip()
    return v in ("buyer", "verified-purchase", "admin", "web-shop", "true") or "buyer" in v


def check_product_relevance(prod_title: str, text_low: str, rules: Dict[str, Any]) -> List[str]:
    """检测评价正文与当前商品是否明显不符（跨行业离题 / 品类冲突 / 系列张冠李戴）。"""
    rel = rules.get("product_relevance") or {}
    if not rel or not prod_title or prod_title == "—":
        return []
    prod_low = prod_title.lower()
    if any(sk in prod_low for sk in rel.get("skip_product_titles", [])):
        return []

    issues: List[str] = []
    for kw in rel.get("off_topic_keywords", []):
        if re.search(rf"(?<!\w){re.escape(kw.lower())}(?!\w)", text_low):
            issues.append(f"评价内容与当前品类明显无关（命中离题词 `{kw}`）")
            break
    for rule in rel.get("category_conflict_rules", []):
        has_any = [k.lower() for k in rule.get("product_has_any", [])]
        not_any = [k.lower() for k in rule.get("product_not_any", [])]
        if any(k in prod_low for k in has_any) and not any(k in prod_low for k in not_any):
            conflict_terms = [k.lower() for k in rule.get("review_must_not_only_talk_about", [])]
            expected_terms = [k.lower() for k in rule.get("review_expected_any", [])]
            hit_conflict = [t for t in conflict_terms if t in text_low]
            if hit_conflict and not any(t in text_low for t in expected_terms):
                issues.append(f"品类不符（{rule.get('name')}：正文提 `{hit_conflict[0]}` 且未提本品特征）")
                break
    series_names = [s.lower() for s in rel.get("series_names", [])]
    pairing_words = [p.lower() for p in rel.get("pairing_context_words", [])]
    current_series = [s for s in series_names if re.search(rf"(?<!\w){re.escape(s)}(?!\w)", prod_low)]
    if current_series:
        mentioned_others = [
            s for s in series_names
            if s not in current_series and re.search(rf"(?<!\w){re.escape(s)}(?!\w)", text_low)
        ]
        mentions_current = any(re.search(rf"(?<!\w){re.escape(s)}(?!\w)", text_low) for s in current_series)
        if mentioned_others and not mentions_current and not any(p in text_low for p in pairing_words):
            issues.append(f"疑似串品评价（本品为 `{current_series[0]}`，正文却指名 `{mentioned_others[0]}`）")
    return issues


def fetch_reviews_since(
    domain: str,
    token: str,
    cutoff_utc: Optional[dt.datetime],
    stop_after_id: Optional[int] = None,
    max_pages: int = 20,
) -> List[Dict[str, Any]]:
    collected: List[Dict[str, Any]] = []
    for page in range(1, max_pages + 1):
        params = urllib.parse.urlencode(
            {"shop_domain": domain, "api_token": token, "per_page": 100, "page": page}
        )
        req = urllib.request.Request(
            f"{API_BASE}?{params}",
            headers={"Accept": "application/json", "User-Agent": "ShopifySkillAudit/2.0"},
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            raise RuntimeError(f"Judge.me API HTTP {exc.code}（请核对 shop_domain 与 Private API Token）") from None
        except urllib.error.URLError as exc:
            raise RuntimeError(f"无法连接 Judge.me API：{exc.reason}") from None

        batch = payload.get("reviews") or []
        if not batch:
            break

        reached_stop = False
        for rev in batch:
            rid = rev.get("id")
            if stop_after_id is not None and rid is not None and int(rid) <= int(stop_after_id):
                reached_stop = True
                continue
            if cutoff_utc is not None:
                created = parse_iso_utc(str(rev.get("created_at") or ""))
                if created and created < cutoff_utc:
                    reached_stop = True
                    continue
            collected.append(rev)

        if reached_stop or len(batch) < 100:
            break
    return collected


def audit_reviews(reviews: List[Dict[str, Any]], rules: Dict[str, Any]) -> Dict[str, Any]:
    active_reviews = [r for r in reviews if not is_hidden_or_moderated(r)]
    skipped_hidden = len(reviews) - len(active_reviews)

    test_words = [w.lower() for w in rules.get("high_risk_test_words", [])]
    profanity_res = [re.compile(p, re.IGNORECASE) for p in rules.get("high_risk_profanity_regex", [])]
    spam_res = [re.compile(p, re.IGNORECASE) for p in rules.get("high_risk_spam_regex", [])]
    attack_words = [w.lower() for w in rules.get("suspicious_attack_words", [])]
    whitelist = [w.lower() for w in rules.get("brand_domain_whitelist", [])]
    geo_neg_themes = rules.get("geo_negative_themes", {})
    geo_pos_signals = [s.lower() for s in rules.get("geo_positive_signals", [])]
    beh = rules.get("behavioral", {})
    repeat_len = int(beh.get("min_gibberish_repeat_len", 5))
    burst_n = int(beh.get("burst_same_author_count", 2))
    low_rating = int(beh.get("low_rating_threshold", 3))

    author_products: Dict[str, List[str]] = defaultdict(list)
    body_counts = Counter()
    for r in active_reviews:
        reviewer = r.get("reviewer") or {}
        akey = (reviewer.get("email") or reviewer.get("name") or "").strip().lower()
        prod = str(r.get("product_title") or (r.get("product") or {}).get("title") or "").strip()
        if akey:
            author_products[akey].append(prod)
        bkey = re.sub(r"\s+", " ", str(r.get("body") or "").strip().lower())
        if len(bkey) >= 12:
            body_counts[bkey] += 1

    red_list: List[Dict[str, Any]] = []
    yellow_list: List[Dict[str, Any]] = []
    blue_list: List[Dict[str, Any]] = []
    geo_gold_list: List[Dict[str, Any]] = []
    clean_count = 0

    for r in active_reviews:
        title = str(r.get("title") or "").strip()
        body = str(r.get("body") or "").strip()
        reviewer = r.get("reviewer") or {}
        author_name = str(reviewer.get("name") or "Anonymous").strip()
        author_email = str(reviewer.get("email") or "—").strip()
        prod_title = str(r.get("product_title") or (r.get("product") or {}).get("title") or "—").strip()
        text_all = f"{title} {body}".strip()
        text_low = text_all.lower()
        rating = int(r.get("rating") or 0)
        verified = is_verified_buyer(r)

        red_reasons: List[str] = []
        yellow_reasons: List[str] = []
        seo_geo_notes: List[str] = []

        for w in test_words:
            if re.search(rf"(?<!\w){re.escape(w)}(?!\w)", text_low) or author_name.lower() in ("test", "demo", "testing"):
                red_reasons.append(f"命中测试/占位词: `{w}`")
                seo_geo_notes.append("伤 SEO/GEO：测试词留在公开 PDP 会降低 E-E-A-T 信任度")
                break
        for rx in profanity_res:
            m = rx.search(text_all)
            if m:
                red_reasons.append(f"命中脏话/辱骂词: `{m.group(0)}`")
                seo_geo_notes.append("伤 SEO：脏话影响页面质量与安全检索")
                break
        for rx in spam_res:
            m = rx.search(text_all)
            if m:
                hit = m.group(0).lower()
                if not any(wl in hit for wl in whitelist):
                    red_reasons.append(f"命中外链/垃圾导流: `{m.group(0)}`")
                    seo_geo_notes.append("伤 SEO：垃圾外链易触发 Google Spam 降权")
                    break
        if re.search(rf"(.)\1{{{repeat_len - 1},}}", text_all):
            red_reasons.append("疑似刷屏/重复无意义字符")
        elif len(re.sub(r"[\W_]+", "", text_all)) < int(beh.get("min_meaningful_chars", 3)) and text_all:
            red_reasons.append("正文过短或纯符号")

        akey = (author_email if author_email != "—" else author_name).strip().lower()
        prods = author_products.get(akey, [])
        is_normal_shop_plus_prod = (
            verified
            and len(prods) == 2
            and any("shop reviews" in p.lower() for p in prods)
            and any("shop reviews" not in p.lower() for p in prods)
        )
        if akey and len(prods) >= burst_n and not is_normal_shop_plus_prod:
            yellow_reasons.append(f"同账号短期高频提交（{len(prods)} 条）")

        bkey = re.sub(r"\s+", " ", body.lower())
        if len(bkey) >= 12 and body_counts[bkey] >= 2:
            yellow_reasons.append(f"跨评价复制粘贴雷同文案（{body_counts[bkey]} 条完全一致）")
            seo_geo_notes.append("严重伤 SEO/GEO：同商品页重复 UGC 可能触发 Google Reviews Spam 降权或丧失星级富摘要")

        hit_attacks = [w for w in attack_words if re.search(rf"(?<!\w){re.escape(w)}(?!\w)", text_low)]
        if not verified and rating <= 2:
            yellow_reasons.append("未验证购买 + 1~2 星差评")
            seo_geo_notes.append("伤 GEO：未验证极端差评易被 AI 搜索引擎抓入品牌负面摘要")
        if hit_attacks and not verified:
            yellow_reasons.append(f"未验证购买且含攻击词: {', '.join(hit_attacks[:3])}")

        rel_issues = check_product_relevance(prod_title, text_low, rules)
        if rel_issues:
            yellow_reasons.extend(rel_issues)
            seo_geo_notes.append("伤 SEO/GEO：评价与当前商品不符会污染商品页语义相关性，并误导 AI 搜索引擎回答该商品特征")

        geo_neg_hits = [t for t, kws in geo_neg_themes.items() if any(kw in text_low for kw in kws)]
        item = {
            "id": r.get("id"),
            "created_at": r.get("created_at"),
            "rating": rating,
            "verified": str(r.get("verified") or "none"),
            "product_title": prod_title,
            "author_name": author_name,
            "author_email": author_email,
            "title": title or "(无标题)",
            "body_snippet": (body[:220] + "…") if len(body) > 220 else body,
            "reasons": red_reasons + yellow_reasons,
            "seo_geo_impact": "；".join(dict.fromkeys(seo_geo_notes)),
        }

        if red_reasons:
            red_list.append(item)
        elif yellow_reasons:
            yellow_list.append(item)
        elif verified and rating <= low_rating:
            theme_str = f"（GEO 负面主题：{', '.join(geo_neg_hits)}）" if geo_neg_hits else ""
            item["reasons"] = [f"已验证购买真实差评{theme_str}（FTC 合规严禁删评，转客服挽回）"]
            item["seo_geo_impact"] = "高 GEO 影响：建议在 Judge.me 公开用自然美式英文专业回复解决方案，供 AI 爬虫抓取售后兜底力"
            blue_list.append(item)
        else:
            clean_count += 1
            sig_hits = [s for s in geo_pos_signals if s in text_low]
            if verified and rating == 5 and len(body) >= 160 and len(sig_hits) >= 3:
                item["seo_geo_impact"] = f"高 GEO 黄金好评（实体词：{', '.join(sig_hits[:5])}），建议加精置顶"
                geo_gold_list.append(item)

    return {
        "total_fetched": len(reviews),
        "skipped_hidden": skipped_hidden,
        "active_scanned": len(active_reviews),
        "clean_count": clean_count,
        "red_high_risk": red_list,
        "yellow_suspicious": yellow_list,
        "blue_verified_negative": blue_list,
        "geo_gold_reviews": geo_gold_list[:5],
        "all_active_reviews": [
            {
                "id": r.get("id"),
                "created_at": r.get("created_at"),
                "rating": int(r.get("rating") or 0),
                "verified": str(r.get("verified") or "none"),
                "product_title": str(r.get("product_title") or (r.get("product") or {}).get("title") or "—").strip(),
                "author_name": str((r.get("reviewer") or {}).get("name") or "Anonymous").strip(),
                "author_email": str((r.get("reviewer") or {}).get("email") or "—").strip(),
                "title": str(r.get("title") or "").strip() or "(无标题)",
                "body": str(r.get("body") or "").strip()[:500],
            }
            for r in active_reviews
        ],
    }


def render_markdown(result: Dict[str, Any], window_label: str) -> str:
    lines = [
        f"# Judge.me 评价风控与 SEO/GEO 巡检报告（{window_label}）",
        "",
        f"- **拉取总数**：{result['total_fetched']} 条（已忽略已隐藏：{result['skipped_hidden']} 条；**实际巡检在架公开评：{result['active_scanned']} 条**）",
        f"- **🔴 高危垃圾/测试/脏话**：{len(result['red_high_risk'])} 条 ｜ **🟡 疑似虚假/重复文案**：{len(result['yellow_suspicious'])} 条 ｜ **🔵 真实差评（伤 GEO）**：{len(result['blue_verified_negative'])} 条 ｜ **🌟 GEO 黄金好评**：{len(result['geo_gold_reviews'])} 条",
        "",
    ]

    def append_sec(title: str, items: List[Dict[str, Any]]) -> None:
        lines.append(f"## {title}")
        if not items:
            lines.append("- 无命中记录 ✅\n")
            return
        for it in items:
            lines.append(
                f"- **标题：`{it['title']}`** | 邮箱：`{it['author_email']}` | 作者：{it['author_name']} | ⭐{it['rating']} | Verified: `{it['verified']}`"
            )
            lines.append(f"  - **商品**：{it['product_title']} ｜ **时间**：{it['created_at']}")
            if it.get("reasons"):
                lines.append(f"  - **原因**：{'；'.join(it['reasons'])}")
            if it.get("seo_geo_impact"):
                lines.append(f"  - **SEO / GEO 影响**：{it['seo_geo_impact']}")
            lines.append(f"  - **正文**：{it['body_snippet']}")
        lines.append("")

    append_sec("🔴 高危垃圾 / 测试 / 脏话（建议立即隐藏）", result["red_high_risk"])
    append_sec("🟡 疑似虚假 / 重复文案（伤 SEO/GEO）", result["yellow_suspicious"])
    append_sec("🔵 真实客户差评（伤 GEO：严禁删评，须公开英文回复 + 挽回）", result["blue_verified_negative"])
    append_sec("🌟 高价值 GEO 黄金好评（建议加精）", result["geo_gold_reviews"])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="通用 Judge.me 评价风控与 SEO/GEO 巡检工具")
    parser.add_argument("--incremental", action="store_true", help="增量模式：仅巡检 state.json 断点之后的新评价")
    parser.add_argument("--hours", type=int, default=24, help="回溯小时数（默认 24）")
    parser.add_argument("--days", type=int, default=None, help="回溯天数（覆盖 --hours）")
    parser.add_argument("--env", type=str, default=".env", help=".env 凭据文件路径")
    parser.add_argument("--config", type=str, default=DEFAULT_RULES, help="规则词库 JSON 路径")
    parser.add_argument("--output-dir", type=str, default="output", help="输出与 state.json 落盘目录")
    parser.add_argument("--no-update-state", action="store_true", help="仅复核，不更新断点")
    args = parser.parse_args()

    state_path = os.path.join(args.output_dir, "state.json")
    state = load_state(state_path)
    stop_after_id: Optional[int] = None
    cutoff_utc: Optional[dt.datetime] = None

    if args.incremental and state.get("last_seen_review_id"):
        stop_after_id = int(state["last_seen_review_id"])
        window_label = f"增量巡检（自 Review #{stop_after_id} 之后）"
    else:
        hours = args.days * 24 if args.days is not None else args.hours
        cutoff_utc = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=hours)
        window_label = f"近 {args.days} 天" if args.days is not None else f"近 {hours} 小时"

    try:
        domain, token = get_credentials(args.env)
        with open(args.config, "r", encoding="utf-8") as f:
            rules = json.load(f)
        reviews = fetch_reviews_since(domain, token, cutoff_utc=cutoff_utc, stop_after_id=stop_after_id)
    except Exception as exc:  # noqa: BLE001
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1

    result = audit_reviews(reviews, rules)
    md = render_markdown(result, window_label)

    if not args.no_update_state:
        max_id = state.get("last_seen_review_id")
        max_created = state.get("last_seen_created_at")
        for r in reviews:
            rid = r.get("id")
            if rid is not None and (max_id is None or int(rid) > int(max_id)):
                max_id = int(rid)
                max_created = r.get("created_at")
        save_state(
            state_path,
            {
                "last_seen_review_id": max_id,
                "last_seen_created_at": max_created,
                "last_run_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            },
        )

    os.makedirs(args.output_dir, exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y-%m-%d")
    json_path = os.path.join(args.output_dir, f"audit_{stamp}.json")
    md_path = os.path.join(args.output_dir, f"audit_{stamp}.md")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)
    with open(os.path.join(args.output_dir, "latest_run.json"), "w", encoding="utf-8") as f:
        json.dump(
            {
                "run_at": dt.datetime.now().isoformat(timespec="seconds"),
                "active_scanned": result["active_scanned"],
                "skipped_hidden": result["skipped_hidden"],
                "red_count": len(result["red_high_risk"]),
                "yellow_count": len(result["yellow_suspicious"]),
                "blue_count": len(result["blue_verified_negative"]),
                "json_path": json_path,
                "md_path": md_path,
            },
            f,
            ensure_ascii=False,
            indent=2,
        )
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
