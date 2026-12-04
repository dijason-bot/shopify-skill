#!/usr/bin/env python3
"""
通用 Shopify DTC 8 页 A4 日报 HTML 渲染与 PDF 导出脚本（零第三方依赖，调用本地 Chrome Headless）。
用法：
  python3 skills/dtc-daily-report/scripts/render_report.py \
    --input report.json \
    --output output/daily_report.pdf
"""

import argparse
import html
import json
import os
import subprocess
import sys
from typing import Any, Dict, List

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
DEFAULT_CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def esc(val: Any) -> str:
    return html.escape("" if val is None else str(val))


def render_table(tbl: Dict[str, Any]) -> str:
    headers = tbl.get("headers", [])
    rows = tbl.get("rows", [])
    num_cols = set(tbl.get("num_cols", []))
    ths = "".join(
        f'<th class="{"num" if i in num_cols else ""}">{esc(h)}</th>'
        for i, h in enumerate(headers)
    )
    trs = []
    for row in rows:
        tds = "".join(
            f'<td class="{"num" if i in num_cols else ""}">{esc(cell)}</td>'
            for i, cell in enumerate(row)
        )
        trs.append(f"<tr>{tds}</tr>")
    return f"<table><thead><tr>{ths}</tr></thead><tbody>{''.join(trs)}</tbody></table>"


def render_page(page: Dict[str, Any], meta: Dict[str, Any], page_no: int, total_pages: int) -> str:
    parts: List[str] = []
    parts.append(
        f'<div class="topbar">'
        f'<span class="left">{esc(meta.get("brand", "FRESHINE"))} / 经营分析</span>'
        f'<span class="right">{esc(meta.get("report_date", ""))} / {esc(meta.get("edition", "深度复盘"))}</span>'
        f'</div>'
    )
    if page.get("kicker"):
        parts.append(f'<div class="kicker">{esc(page["kicker"])}</div>')
    parts.append(f'<h1>{esc(page.get("headline", ""))}</h1>')
    if page.get("subtitle"):
        parts.append(f'<div class="subtitle">{esc(page["subtitle"])}</div>')

    # KPI Cards
    kpis = page.get("kpis", [])
    if kpis:
        cards = []
        for k in kpis:
            cards.append(
                f'<div class="kpi-card">'
                f'<div class="kpi-label">{esc(k.get("label"))}</div>'
                f'<div class="kpi-val">{esc(k.get("value"))}</div>'
                f'<div class="kpi-sub">{esc(k.get("sub"))}</div>'
                f'</div>'
            )
        parts.append(f'<div class="kpi-grid">{"".join(cards)}</div>')

    # Health Lights
    lights = page.get("health_lights", [])
    if lights:
        pills = [
            f'<span class="pill {esc(lt.get("status", "green"))}">{esc(lt.get("metric"))}：{esc(lt.get("detail"))}</span>'
            for lt in lights
        ]
        parts.append(f'<div class="lights">{"".join(pills)}</div>')

    # Sections
    for sec in page.get("sections", []):
        if sec.get("heading"):
            parts.append(f'<h2>{esc(sec["heading"])}</h2>')
        for p in sec.get("paragraphs", []):
            parts.append(f'<p>{esc(p)}</p>')
        if sec.get("table"):
            parts.append(render_table(sec["table"]))
        if sec.get("callout"):
            co = sec["callout"]
            parts.append(
                f'<div class="callout">'
                f'<div class="title">{esc(co.get("title"))}</div>'
                f'<div>{esc(co.get("body"))}</div>'
                f'</div>'
            )
        for act in sec.get("actions", []):
            parts.append(
                f'<div class="action-card">'
                f'<div class="action-head"><span>{esc(act.get("priority", ""))} · {esc(act.get("owner", ""))} ｜ {esc(act.get("title", ""))}</span>'
                f'<span>复查：{esc(act.get("review_time", ""))}</span></div>'
                f'<p>{esc(act.get("steps", ""))}</p>'
                f'<div class="action-meta"><b>为什么重要：</b>{esc(act.get("why", ""))}<br>'
                f'<b>通过条件：</b>{esc(act.get("pass_criteria", ""))}</div>'
                f'</div>'
            )

    parts.append(
        f'<div class="footer">'
        f'<span>{esc(meta.get("footer_note", "内部经营复盘"))}</span>'
        f'<span>{page_no} / {total_pages}</span>'
        f'</div>'
    )
    return f'<section class="page">{"".join(parts)}</section>'


def main() -> int:
    parser = argparse.ArgumentParser(description="渲染 Freshine 日报 HTML 并导出 PDF")
    parser.add_argument("--input", required=True, help="结构化日报 JSON 路径")
    parser.add_argument("--output", required=True, help="输出 PDF 路径")
    parser.add_argument("--html-only", action="store_true", help="仅生成 HTML，不调用 Chrome 导出 PDF")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        doc = json.load(f)

    template_path = os.path.join(PROJECT_DIR, "templates", "daily_report.html")
    with open(template_path, "r", encoding="utf-8") as f:
        tpl = f.read()

    meta = doc.get("meta", {})
    pages = doc.get("pages", [])
    pages_html = "\n".join(
        render_page(p, meta, i + 1, len(pages)) for i, p in enumerate(pages)
    )
    rendered = (
        tpl.replace("{{ brand }}", esc(meta.get("brand", "FRESHINE")))
        .replace("{{ report_date }}", esc(meta.get("report_date", "")))
        .replace("{{ pages_html }}", pages_html)
    )

    out_pdf = os.path.abspath(args.output)
    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    out_html = os.path.splitext(out_pdf)[0] + ".html"
    with open(out_html, "w", encoding="utf-8") as f:
        f.write(rendered)
    print(f"[OK] HTML rendered: {out_html}")

    if args.html_only:
        return 0

    chrome_path = os.environ.get("CHROME_PATH", DEFAULT_CHROME)
    cmd = [
        chrome_path,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={out_pdf}",
        f"file://{out_html}",
    ]
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if proc.returncode != 0:
        print(f"[ERROR] Chrome PDF export failed: {proc.stderr}", file=sys.stderr)
        return proc.returncode

    print(f"[OK] PDF exported: {out_pdf}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
