#!/usr/bin/env python3
"""
Freshine 每日经营数据自动化拉取、对账与红绿灯评估脚本（v4.0 · 对接 16 个 MCP 工具）。
用法：
  python3 daily-report/scripts/fetch_daily_data.py --date 2026-11-24
"""

import argparse
import datetime as dt
import json
import os
import sys
from typing import Any, Dict, List, Optional, Tuple

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

from mcp_client import FreshineMCPClient, load_config  # noqa: E402


def shift_date(date_str: str, days: int) -> str:
    d = dt.date.fromisoformat(date_str)
    return (d + dt.timedelta(days=days)).isoformat()


def safe_call(fn, *args: Any, **kwargs: Any) -> Tuple[Optional[Any], Optional[str]]:
    try:
        return fn(*args, **kwargs), None
    except Exception as exc:  # noqa: BLE001
        return None, str(exc)


def _to_float(val: Any) -> float:
    try:
        return float(val) if val is not None else 0.0
    except (TypeError, ValueError):
        return 0.0


def classify_order(order: Dict[str, Any], cfg: Dict[str, Any]) -> str:
    """按商品行与单价区分：formal / paid_swatch / free_swatch / price_diff。"""
    cls_cfg = cfg["classification"]
    sample_kws = [k.lower() for k in cls_cfg["sample_keywords"]]
    diff_kws = [k.lower() for k in cls_cfg["price_diff_keywords"]]

    items = order.get("items") or order.get("line_items") or []
    total = _to_float(order.get("total", order.get("subtotal")))

    if not items:
        return "free_swatch" if total <= 0.001 else "formal"

    titles = [str(it.get("title") or it.get("product_title") or "").lower() for it in items]
    unit_prices = [_to_float(it.get("unit_price", it.get("line_total", 0))) for it in items]
    is_swatch_item = [
        (any(kw in t for kw in sample_kws) or ("#" in t and p <= 5.0) or (0 < p <= 3.0))
        for t, p in zip(titles, unit_prices)
    ]
    all_sample = bool(items) and all(is_swatch_item)
    all_diff = bool(titles) and all(any(kw in t for kw in diff_kws) for t in titles if t)

    if all_sample:
        return "free_swatch" if total <= 0.001 else "paid_swatch"
    if all_diff:
        return "price_diff"
    return "formal"


def analyze_orders(orders_payload: Any, cfg: Dict[str, Any]) -> Dict[str, Any]:
    """订单四分类、真实折后净额 SKU 拆解、折扣码/自动满减统计、Worry-Free 净附购与对账恒等式。"""
    if isinstance(orders_payload, dict):
        orders = orders_payload.get("data") or orders_payload.get("orders") or []
    elif isinstance(orders_payload, list):
        orders = orders_payload
    else:
        return {"available": False, "note": "无订单明细结构"}

    service_kws = [k.lower() for k in cfg["classification"]["service_keywords"]]
    buckets = {"formal": [], "paid_swatch": [], "free_swatch": [], "price_diff": []}
    worry_free_orders = 0
    worry_free_gross = 0.0
    worry_free_net = 0.0
    total_discounts = 0.0
    total_shipping = 0.0
    total_tip = 0.0
    total_refunded = 0.0
    total_gross = 0.0
    discount_code_counts: Dict[str, int] = {}
    auto_discount_titles: Dict[str, int] = {}
    all_amounts: List[Tuple[str, float]] = []
    sku_net: Dict[str, Dict[str, Any]] = {}

    for o in orders:
        cat = classify_order(o, cfg)
        amt = _to_float(o.get("total"))
        oid = str(o.get("name") or o.get("id") or "")
        buckets[cat].append({"order": oid, "amount": amt})
        all_amounts.append((oid, amt))

        total_discounts += _to_float(o.get("total_discounts"))
        total_shipping += _to_float(o.get("total_shipping"))
        total_tip += _to_float(o.get("total_tip"))
        total_refunded += _to_float(o.get("total_refunded"))

        for code in (o.get("discount_codes") or []):
            c = str(code).strip()
            if c:
                discount_code_counts[c] = discount_code_counts.get(c, 0) + 1

        items = o.get("items") or o.get("line_items") or []
        has_service = False
        seen_auto_titles = set()
        for it in items:
            raw_title = str(it.get("title") or it.get("product_title") or "Unknown")
            title_l = raw_title.lower()
            gross_val = _to_float(it.get("line_total", it.get("unit_price")))
            net_val = _to_float(it.get("net_line_total", gross_val))
            total_gross += gross_val
            qty = int(_to_float(it.get("quantity", 1)))

            for alloc in (it.get("discount_allocations") or []):
                if alloc.get("type") == "AUTOMATIC" and alloc.get("title"):
                    seen_auto_titles.add(str(alloc["title"]))

            if any(kw in title_l for kw in service_kws):
                has_service = True
                worry_free_gross += gross_val
                worry_free_net += net_val
            elif cat == "formal" and gross_val > 0:
                short = raw_title.split(" – ")[0].split(" - ")[0][:42]
                rec = sku_net.setdefault(short, {"qty": 0, "gross": 0.0, "net": 0.0, "orders": 0})
                rec["qty"] += qty
                rec["gross"] = round(rec["gross"] + gross_val, 2)
                rec["net"] = round(rec["net"] + net_val, 2)
                rec["orders"] += 1

        for at in seen_auto_titles:
            auto_discount_titles[at] = auto_discount_titles.get(at, 0) + 1
        if has_service and cat == "formal":
            worry_free_orders += 1

    total_orders = len(orders)
    total_amount = round(sum(a for _, a in all_amounts), 2)
    formal_count = len(buckets["formal"])
    formal_amount = round(sum(x["amount"] for x in buckets["formal"]), 2)
    paid_swatch_count = len(buckets["paid_swatch"])
    paid_swatch_amount = round(sum(x["amount"] for x in buckets["paid_swatch"]), 2)
    free_swatch_count = len(buckets["free_swatch"])
    price_diff_count = len(buckets["price_diff"])
    price_diff_amount = round(sum(x["amount"] for x in buckets["price_diff"]), 2)

    sorted_orders = sorted(all_amounts, key=lambda x: x[1], reverse=True)
    top3 = sorted_orders[:3]
    top3_sum = round(sum(a for _, a in top3), 2)
    top3_share_pct = round((top3_sum / total_amount * 100.0), 1) if total_amount > 0 else None

    sum_parts = round(formal_amount + paid_swatch_amount + price_diff_amount, 2)
    reconciled = abs(total_amount - sum_parts) < 0.02
    denom = total_amount + total_discounts
    discount_rate_pct = round(total_discounts / denom * 100.0, 1) if denom > 0 else 0.0

    top_skus = sorted(
        [{"title": k, **v} for k, v in sku_net.items()],
        key=lambda x: x["net"],
        reverse=True,
    )[:10]

    return {
        "available": True,
        "total_orders": total_orders,
        "total_amount": total_amount,
        "total_gross": round(total_gross, 2),
        "total_discounts": round(total_discounts, 2),
        "discount_rate_pct": discount_rate_pct,
        "total_shipping": round(total_shipping, 2),
        "total_tip": round(total_tip, 2),
        "total_refunded": round(total_refunded, 2),
        "discount_code_counts": discount_code_counts,
        "auto_discount_titles": auto_discount_titles,
        "formal_orders": formal_count,
        "formal_amount": formal_amount,
        "formal_aov": round(formal_amount / formal_count, 2) if formal_count else None,
        "formal_share_orders_pct": round(formal_count / total_orders * 100.0, 1) if total_orders else None,
        "paid_swatch_orders": paid_swatch_count,
        "paid_swatch_amount": paid_swatch_amount,
        "free_swatch_orders": free_swatch_count,
        "price_diff_orders": price_diff_count,
        "price_diff_amount": price_diff_amount,
        "top3_orders": [{"order": oid, "amount": amt} for oid, amt in top3],
        "top3_sum": top3_sum,
        "top3_share_pct": top3_share_pct,
        "worry_free_formal_orders": worry_free_orders,
        "worry_free_attach_rate_pct": round(worry_free_orders / formal_count * 100.0, 1) if formal_count else None,
        "worry_free_gross_amount": round(worry_free_gross, 2),
        "worry_free_net_amount": round(worry_free_net, 2),
        "top_skus_by_net": top_skus,
        "reconciliation_identity_passed": reconciled,
        "reconciliation_diff": round(total_amount - sum_parts, 2),
    }


def compute_ads_rolling_cohorts(
    snapshots_payload: Any,
    lag_payload: Any,
    cfg: Dict[str, Any],
) -> List[Dict[str, Any]]:
    """
    结合 get_conversion_snapshots（近 7/14 日满 D7 滚动池化 ROAS）与 get_conversion_lag（各系列真实 M14 成熟度），
    自动计算「完整成熟预期 ROAS = 近14日池化 ROAS ÷ 该系列 M14 成熟度」并做红绿灯预算判定。
    """
    if not isinstance(snapshots_payload, dict):
        return []
    maturity = snapshots_payload.get("maturity") or []
    if not isinstance(maturity, list):
        return []

    lag_map = (lag_payload or {}).get("maturity_pct") or {}
    th = cfg["thresholds"]
    target_roas = th.get("ads_mature_roas_target", 2.0)
    red_roas = th.get("ads_mature_roas_red", 1.5)

    by_camp: Dict[str, List[Dict[str, Any]]] = {}
    for m in maturity:
        if int(m.get("latest_days") or 0) >= 7 and _to_float(m.get("cost")) > 0:
            cn = str(m.get("campaign_name") or "Unknown")
            by_camp.setdefault(cn, []).append(m)

    results: List[Dict[str, Any]] = []
    for cn, rows in by_camp.items():
        rows_sorted = sorted(rows, key=lambda x: str(x.get("interaction_date") or ""), reverse=True)
        w7 = rows_sorted[:7]
        w14 = rows_sorted[:14]

        c7 = round(sum(_to_float(x.get("cost")) for x in w7), 2)
        v7 = round(sum(_to_float(x.get("latest_value")) for x in w7), 2)
        r7 = round(v7 / c7, 2) if c7 > 0 else None

        c14 = round(sum(_to_float(x.get("cost")) for x in w14), 2)
        v14 = round(sum(_to_float(x.get("latest_value")) for x in w14), 2)
        r14 = round(v14 / c14, 2) if c14 > 0 else None

        # 用该系列真实 M14 成熟度做周期校准（M14 缺失时默认不放大）
        camp_lag = lag_map.get(cn) or {}
        m14_pct = camp_lag.get("M14")
        m30_pct = camp_lag.get("M30")
        if r14 is not None and m14_pct and float(m14_pct) > 0:
            expected_mature_roas = round(r14 / (float(m14_pct) / 100.0), 2)
        else:
            expected_mature_roas = r14

        ref_r = expected_mature_roas if expected_mature_roas is not None else (r7 or 0.0)
        if ref_r >= target_roas:
            status, action = "green", "校准预期达标（≥2.0），稳健维持或小步扩量（≤15%）"
        elif ref_r >= red_roas:
            status, action = "yellow", "校准预期观察区（1.5–2.0），稳预算、砍低效商品/词"
        else:
            status, action = "red", "校准预期仍低于 1.5，严禁加预算，优先止血或查落地页"

        results.append(
            {
                "campaign_name": cn,
                "w7_cost": c7,
                "w7_roas": r7,
                "w14_cost": c14,
                "w14_roas": r14,
                "m14_pct": m14_pct,
                "m30_pct": m30_pct,
                "expected_mature_roas": expected_mature_roas,
                "status": status,
                "decision": action,
            }
        )

    return sorted(results, key=lambda x: x["w14_cost"], reverse=True)


def evaluate_health_lights(order_stats: Dict[str, Any], cfg: Dict[str, Any]) -> List[Dict[str, str]]:
    """按配置阈值生成红绿灯健康度条目。"""
    th = cfg["thresholds"]
    lights: List[Dict[str, str]] = []

    top3_pct = order_stats.get("top3_share_pct")
    if top3_pct is not None:
        if top3_pct > th["top3_concentration_red_pct"]:
            status, msg = "red", f"Top 3 占比 {top3_pct}%（>{th['top3_concentration_red_pct']}%，单日大单集中，暂缓扩量）"
        elif top3_pct >= th["top3_concentration_yellow_pct"]:
            status, msg = "yellow", f"Top 3 占比 {top3_pct}%（中等集中，关注中腰部正式单）"
        else:
            status, msg = "green", f"Top 3 占比 {top3_pct}%（收入分布健康）"
        lights.append({"metric": "Top 3 大单集中度", "status": status, "detail": msg})

    wf_pct = order_stats.get("worry_free_attach_rate_pct")
    if wf_pct is not None:
        if wf_pct >= th["worry_free_attach_green_pct"]:
            status, msg = "green", f"附购率 {wf_pct}%（达标 ≥{th['worry_free_attach_green_pct']}%）"
        elif wf_pct >= th["worry_free_attach_red_pct"]:
            status, msg = "yellow", f"附购率 {wf_pct}%（观察区间，核查移动端展示）"
        else:
            status, msg = "red", f"附购率 {wf_pct}%（低于 {th['worry_free_attach_red_pct']}%，优先手测购物车）"
        lights.append({"metric": "Worry-Free 附购率", "status": status, "detail": msg})

    if order_stats.get("available"):
        passed = order_stats.get("reconciliation_identity_passed", False)
        lights.append(
            {
                "metric": "逐单对账恒等式",
                "status": "green" if passed else "red",
                "detail": "逐单合计与四分类拆解 100% 对平" if passed else f"存在差额 ${order_stats.get('reconciliation_diff')}",
            }
        )

    return lights


def main() -> int:
    parser = argparse.ArgumentParser(description="Freshine 每日经营数据自动化拉取与对账（v4.0）")
    parser.add_argument("--date", required=True, help="美西目标经营日 YYYY-MM-DD（通常为昨日完整日）")
    parser.add_argument("--compare-date", help="主对照美西日期（默认 date-1）")
    parser.add_argument("--wow-date", help="上周同星期美西日期（默认 date-7）")
    parser.add_argument("--ads-date", help="Google Ads 香港互动日（默认与 --date 相同）")
    args = parser.parse_args()

    target_date = args.date
    compare_date = args.compare_date or shift_date(target_date, -1)
    wow_date = args.wow_date or shift_date(target_date, -7)
    ads_date = args.ads_date or target_date

    cfg = load_config()
    client = FreshineMCPClient()

    raw: Dict[str, Any] = {
        "meta": {
            "generated_at_local": dt.datetime.now().isoformat(timespec="seconds"),
            "target_date_us_west": target_date,
            "compare_date_us_west": compare_date,
            "wow_date_us_west": wow_date,
            "ads_interaction_date_hk": ads_date,
            "mcp_endpoint": client.endpoint,
        },
        "errors": {},
        "data": {},
    }

    calls = [
        ("health", client.health, (), {}),
        (
            "shopify_funnel_dod",
            client.get_shopify_funnel,
            (target_date, target_date),
            {"compare_from": compare_date, "compare_to": compare_date, "by": "total"},
        ),
        (
            "shopify_funnel_wow",
            client.get_shopify_funnel,
            (target_date, target_date),
            {"compare_from": wow_date, "compare_to": wow_date, "by": "total"},
        ),
        ("shopify_orders_target", client.get_order_details, (target_date, target_date), {"date_field": "la", "limit": 500}),
        ("shopify_orders_compare", client.get_order_details, (compare_date, compare_date), {"date_field": "la", "limit": 500}),
        ("shopify_attr_last", client.get_order_attribution, (target_date, target_date), {"model": "last", "group_by": "source"}),
        ("shopify_attr_first", client.get_order_attribution, (target_date, target_date), {"model": "first", "group_by": "source"}),
        ("shopify_attr_orders", client.get_order_attribution, (target_date, target_date), {"model": "last", "group_by": "order"}),
        ("ga4_traffic_human", client.get_traffic_performance, (target_date, target_date), {"by": "channel", "exclude_bots": True}),
        ("ga4_landing_pages", client.get_landing_page_performance, (target_date, target_date), {"group_by": "landing_page"}),
        ("ga4_product_funnel", client.get_product_funnel, (target_date, target_date), {"top": 20}),
        ("ga4_sample_vs_formal", client.get_sample_vs_formal, (target_date, target_date), {"by": "event"}),
        ("ads_campaigns", client.get_ad_performance, (ads_date, ads_date), {"level": "campaign", "cross_check": True}),
        ("ads_structure", client.get_campaign_structure, (), {"status": "ENABLED"}),
        ("ads_conversion_lag", client.get_conversion_lag, (), {}),
        (
            "ads_snapshots",
            client.get_conversion_snapshots,
            (),
            {
                "interaction_date_from": shift_date(ads_date, -35),
                "interaction_date_to": ads_date,
                "include_maturity": True,
            },
        ),
        (
            "ads_products_7d",
            client.get_product_performance,
            (shift_date(ads_date, -6), ads_date),
            {"group_by": "product", "min_cost": 50, "top": 20},
        ),
        (
            "channel_spend_7d",
            client.get_channel_spend_summary,
            (shift_date(target_date, -6), target_date),
            {"include_gmv": True},
        ),
        (
            "omnisend_7d",
            client.get_omnisend_performance,
            (shift_date(target_date, -6), target_date),
            {"group_by": "activity", "top": 15},
        ),
        (
            "omnisend_target_day",
            client.get_omnisend_performance,
            (target_date, target_date),
            {"group_by": "activity", "top": 15},
        ),
    ]

    for key, fn, f_args, f_kwargs in calls:
        res, err = safe_call(fn, *f_args, **f_kwargs)
        if err:
            raw["errors"][key] = err
        else:
            raw["data"][key] = res

    raw_dir = os.path.join(PROJECT_DIR, "data", "raw")
    proc_dir = os.path.join(PROJECT_DIR, "data", "processed")
    os.makedirs(raw_dir, exist_ok=True)
    os.makedirs(proc_dir, exist_ok=True)

    raw_path = os.path.join(raw_dir, f"{target_date}_raw.json")
    with open(raw_path, "w", encoding="utf-8") as f:
        json.dump(raw, f, ensure_ascii=False, indent=2)

    target_order_stats = analyze_orders(raw["data"].get("shopify_orders_target"), cfg)
    compare_order_stats = analyze_orders(raw["data"].get("shopify_orders_compare"), cfg)
    health_lights = evaluate_health_lights(target_order_stats, cfg)
    ads_rolling = compute_ads_rolling_cohorts(
        raw["data"].get("ads_snapshots"),
        raw["data"].get("ads_conversion_lag"),
        cfg,
    )

    summary = {
        "meta": raw["meta"],
        "data_gaps": raw["errors"],
        "health_lights": health_lights,
        "orders_target": target_order_stats,
        "orders_compare": compare_order_stats,
        "shopify_funnel_dod": raw["data"].get("shopify_funnel_dod"),
        "shopify_funnel_wow": raw["data"].get("shopify_funnel_wow"),
        "attribution_last": raw["data"].get("shopify_attr_last"),
        "attribution_first": raw["data"].get("shopify_attr_first"),
        "ga4_traffic_human": raw["data"].get("ga4_traffic_human"),
        "ga4_sample_vs_formal": raw["data"].get("ga4_sample_vs_formal"),
        "ads_campaigns_hk": raw["data"].get("ads_campaigns"),
        "ads_rolling_cohorts": ads_rolling,
        "ads_products_7d": raw["data"].get("ads_products_7d"),
        "channel_spend_7d": raw["data"].get("channel_spend_7d"),
        "omnisend_7d": raw["data"].get("omnisend_7d"),
        "omnisend_target_day": raw["data"].get("omnisend_target_day"),
    }

    summary_path = os.path.join(proc_dir, f"{target_date}_summary.json")
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"[OK] Raw saved: {raw_path}")
    print(f"[OK] Summary saved: {summary_path}")
    if raw["errors"]:
        print(f"[WARN] {len(raw['errors'])} endpoints reported errors: {list(raw['errors'].keys())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
