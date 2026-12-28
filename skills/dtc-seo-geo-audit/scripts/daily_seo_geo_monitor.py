#!/usr/bin/env python3
"""
通用 Shopify/DTC 每日 SEO & GEO 只读监控脚本（零第三方依赖，Python 3.8+）。
所有品牌私有参数（域名、路径、禁词正则、MCP 地址）均通过 --config JSON 注入，严禁硬编码品牌信息。
"""

import argparse
import datetime
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional, Tuple

DEFAULT_AI_BOTS = [
    "OAI-SearchBot",
    "GPTBot",
    "Claude-SearchBot",
    "ClaudeBot",
    "PerplexityBot",
    "Google-Extended",
]


def load_config(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def http_get(url: str, user_agent: str, timeout: int = 20) -> Tuple[Optional[int], str, float, str]:
    start = time.time()
    req = urllib.request.Request(url, headers={"User-Agent": user_agent}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            return resp.status, body, round(time.time() - start, 3), ""
    except urllib.error.HTTPError as e:
        return e.code, "", round(time.time() - start, 3), f"HTTPError: {e.code}"
    except Exception as exc:
        return None, "", round(time.time() - start, 3), str(exc)


def parse_robots_ai_bots(robots_txt: str, ai_bots: List[str]) -> Dict[str, str]:
    blocks: Dict[str, List[str]] = {}
    current_agents: List[str] = []
    for raw_line in robots_txt.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        key, val = [x.strip() for x in line.split(":", 1)]
        low_key = key.lower()
        if low_key == "user-agent":
            current_agents.append(val)
            blocks.setdefault(val, [])
        elif low_key == "disallow" and current_agents:
            for agent in current_agents:
                blocks.setdefault(agent, []).append(val)

    wildcard_blocked = "/" in blocks.get("*", [])
    result: Dict[str, str] = {}
    for bot in ai_bots:
        if bot in blocks:
            result[bot] = "BLOCKED" if "/" in blocks[bot] else "ALLOWED"
        else:
            result[bot] = "BLOCKED (via *)" if wildcard_blocked else "ALLOWED (default)"
    return result


def inspect_html(path: str, html: str, forbidden_patterns: List[str]) -> Dict[str, Any]:
    forbidden_hits: Dict[str, int] = {}
    for pat in forbidden_patterns:
        hits = len(re.findall(pat, html, re.IGNORECASE))
        if hits:
            forbidden_hits[pat] = hits

    findings: Dict[str, Any] = {
        "canonical": "",
        "canonical_ok": False,
        "h1_count": len(re.findall(r"<h1\b", html, re.IGNORECASE)),
        "forbidden_hits": forbidden_hits,
        "forbidden_total": sum(forbidden_hits.values()),
        "nested_product_links": len(
            re.findall(r'href=["\'](?:/collections/[^"\']+/products/[^"\']+)["\']', html, re.IGNORECASE)
        ),
        "howto_schema": False,
        "admin_author": False,
        "jsonld_errors": 0,
        "has_org_same_as": False,
        "schema_types": [],
    }

    canon_match = re.search(
        r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)["\']',
        html,
        re.IGNORECASE,
    )
    if canon_match:
        canon = canon_match.group(1).strip()
        findings["canonical"] = canon
        is_nested = "/collections/" in canon and "/products/" in canon
        findings["canonical_ok"] = (not is_nested) and ("?" not in canon)

    ld_blocks = re.findall(
        r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        html,
        re.IGNORECASE | re.DOTALL,
    )
    schema_types: List[str] = []
    for raw in ld_blocks:
        try:
            data = json.loads(raw.strip())
        except json.JSONDecodeError:
            findings["jsonld_errors"] += 1
            continue
        raw_low = raw.lower()
        if '"howto"' in raw_low:
            findings["howto_schema"] = True
        if '"admin"' in raw_low and '"author"' in raw_low:
            findings["admin_author"] = True
        nodes = data.get("@graph", [data]) if isinstance(data, dict) else (data if isinstance(data, list) else [])
        for node in nodes:
            if not isinstance(node, dict):
                continue
            t = node.get("@type")
            if isinstance(t, list):
                schema_types.extend(str(x) for x in t)
            elif t:
                schema_types.append(str(t))
            if t == "Organization" and node.get("sameAs"):
                findings["has_org_same_as"] = True

    findings["schema_types"] = sorted(set(schema_types))
    return findings


def check_mcp_gsc(endpoint: str) -> Dict[str, Any]:
    if not endpoint:
        return {"reachable": False, "reason": "not_configured"}
    payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}}).encode("utf-8")
    req = urllib.request.Request(endpoint, data=payload, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        tools = [t.get("name") for t in data.get("result", {}).get("tools", []) if "gsc" in t.get("name", "").lower()]
        return {"reachable": True, "gsc_tools": tools}
    except Exception as exc:
        return {"reachable": False, "reason": str(exc)}


def build_report(result: Dict[str, Any], prev: Optional[Dict[str, Any]]) -> str:
    lines = [
        f"# {result['brand_name']} 每日 SEO & GEO 只读监控快报（{result['date']}）",
        "",
        f"- **站点**：`{result['base_url']}`",
        f"- **检测时间**：`{result['timestamp']}`",
        f"- **综合状态**：{result['overall_status']}",
        f"- **sitemap.xml**：`{result['sitemap_status']}`",
        f"- **brand_facts 页**：`{result['brand_facts_status']}`",
        "",
        "## 一、AI 爬虫放行矩阵（robots.txt）",
        "",
        "| 爬虫 | 状态 |",
        "|---|---|",
    ]
    for bot, st in result["ai_bots"].items():
        icon = "🟢" if "ALLOWED" in st else "🔴"
        lines.append(f"| `{bot}` | {icon} {st} |")

    lines.extend([
        "",
        "## 二、核心页面巡检结果",
        "",
        "| 页面 | HTTP | 耗时(s) | H1 | 禁词命中 | 嵌套商品链 | Canonical | JSON-LD 报错 |",
        "|---|---:|---:|---:|---:|---:|---|---|",
    ])
    for row in result["pages"]:
        f = row.get("findings", {})
        status = row.get("status")
        http_str = f"🟢 {status}" if status == 200 else f"🔴 {status or 'ERR'}"
        forb = f.get("forbidden_total", 0)
        nested = f.get("nested_product_links", 0)
        jerr = f.get("jsonld_errors", 0)
        lines.append(
            f"| `{row['path']}` | {http_str} | {row['elapsed_s']} | {f.get('h1_count', '-')} | "
            f"{('🔴 ' + str(forb)) if forb else '🟢 0'} | {('🔴 ' + str(nested)) if nested else '🟢 0'} | "
            f"{'🟢' if f.get('canonical_ok') else '🟡'} | {('🔴 ' + str(jerr)) if jerr else '🟢 0'} |"
        )

    lines.extend(["", "## 三、与昨日快照对比（Diff）", ""])
    if not prev:
        lines.append("- 首次基线快照，暂无历史 diff。")
    else:
        diffs: List[str] = []
        if prev.get("ai_bots") != result.get("ai_bots"):
            diffs.append("- `robots.txt` AI 爬虫规则发生变化，请核对。")
        prev_forb = sum(p.get("findings", {}).get("forbidden_total", 0) for p in prev.get("pages", []))
        curr_forb = sum(p.get("findings", {}).get("forbidden_total", 0) for p in result.get("pages", []))
        if prev_forb != curr_forb:
            diffs.append(f"- 全站抽检禁词命中数：`{prev_forb}` → `{curr_forb}`")
        prev_nested = sum(p.get("findings", {}).get("nested_product_links", 0) for p in prev.get("pages", []))
        curr_nested = sum(p.get("findings", {}).get("nested_product_links", 0) for p in result.get("pages", []))
        if prev_nested != curr_nested:
            diffs.append(f"- 嵌套商品链接数：`{prev_nested}` → `{curr_nested}`")
        lines.extend(diffs if diffs else ["- 🟢 与上次快照相比无异常退化。"])

    mcp = result["mcp_gsc"]
    lines.extend(["", "## 四、可选 MCP GSC 连通状态", ""])
    if mcp.get("reachable"):
        lines.append(f"- 🟢 MCP 在线，可用 GSC 工具：`{', '.join(mcp.get('gsc_tools', []))}`")
    else:
        lines.append(f"- ⚪ MCP 未配置/未连通或已跳过（`{mcp.get('reason', 'skipped')}`）")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="通用 Shopify/DTC 每日 SEO & GEO 只读监控脚本")
    parser.add_argument("--config", required=True, help="品牌 JSON 配置文件路径")
    parser.add_argument("--out-dir", help="覆盖配置文件中的输出快照目录")
    parser.add_argument("--skip-mcp", action="store_true", help="跳过 MCP 检查")
    args = parser.parse_args()

    cfg = load_config(args.config)
    base_url = cfg["base_url"].rstrip("/")
    brand_name = cfg.get("brand_name", base_url)
    user_agent = cfg.get("user_agent", "DTC-SEO-GEO-Monitor/1.0")
    ai_bots = cfg.get("ai_bots", DEFAULT_AI_BOTS)
    core_paths = cfg.get("core_paths", ["/"])
    forbidden_patterns = cfg.get("forbidden_terms_regex", [])
    out_dir = args.out_dir or cfg.get("out_dir", "./seo-geo-snapshots")
    os.makedirs(out_dir, exist_ok=True)

    today = datetime.date.today().isoformat()
    ts = datetime.datetime.now().isoformat(timespec="seconds")

    robots_status, robots_body, _, _ = http_get(f"{base_url}/robots.txt", user_agent)
    sitemap_status, _, _, _ = http_get(f"{base_url}/sitemap.xml", user_agent)
    facts_path = cfg.get("brand_facts_path", "")
    facts_status = http_get(f"{base_url}{facts_path}", user_agent)[0] if facts_path else "N/A"
    ai_bots_res = parse_robots_ai_bots(robots_body, ai_bots) if robots_status == 200 else {b: "UNKNOWN" for b in ai_bots}

    pages_out: List[Dict[str, Any]] = []
    alerts = 0
    for p in core_paths:
        status, body, elapsed, err = http_get(f"{base_url}{p}", user_agent)
        findings = inspect_html(p, body, forbidden_patterns) if status == 200 else {}
        if status != 200 or findings.get("forbidden_total", 0) > 0 or findings.get("howto_schema"):
            alerts += 1
        pages_out.append({"path": p, "status": status, "elapsed_s": elapsed, "error": err, "findings": findings})

    if any("BLOCKED" in v for v in ai_bots_res.values()):
        alerts += 1

    mcp_gsc = {"reachable": False, "reason": "skipped"} if args.skip_mcp else check_mcp_gsc(cfg.get("mcp_endpoint", ""))
    overall = "🟢 全绿灯" if alerts == 0 else f"🔴 检测到 {alerts} 项风险告警"

    result: Dict[str, Any] = {
        "brand_name": brand_name,
        "base_url": base_url,
        "date": today,
        "timestamp": ts,
        "overall_status": overall,
        "robots_status": robots_status,
        "sitemap_status": sitemap_status,
        "brand_facts_status": facts_status,
        "ai_bots": ai_bots_res,
        "pages": pages_out,
        "mcp_gsc": mcp_gsc,
    }

    prev_path = os.path.join(out_dir, "latest.json")
    prev: Optional[Dict[str, Any]] = None
    if os.path.exists(prev_path):
        try:
            with open(prev_path, "r", encoding="utf-8") as f:
                prev = json.load(f)
        except Exception:
            prev = None

    date_json = os.path.join(out_dir, f"monitor_{today}.json")
    date_md = os.path.join(out_dir, f"monitor_{today}.md")
    with open(date_json, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    with open(prev_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    with open(date_md, "w", encoding="utf-8") as f:
        f.write(build_report(result, prev))

    print(f"[OK] 报告已保存: {date_md} | {overall}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
