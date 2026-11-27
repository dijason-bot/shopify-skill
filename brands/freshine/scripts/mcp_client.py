#!/usr/bin/env python3
"""
Freshine 本地只读 MCP 客户端（零第三方依赖，兼容 Python 3.8+）。
连接 http://127.0.0.1:8090/mcp (JSON-RPC 2.0)，封装全部 14 个工具与健康检查。
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_CONFIG_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "config",
    "report_config.json",
)


def load_config(path: str = DEFAULT_CONFIG_PATH) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


class FreshineMCPClient:
    """只读 MCP 客户端，内置 Freshine 口径红线保护。"""

    def __init__(
        self,
        endpoint: Optional[str] = None,
        health_url: Optional[str] = None,
        timeout: int = 60,
    ) -> None:
        cfg = load_config().get("mcp", {})
        self.endpoint = endpoint or cfg.get("endpoint", "http://127.0.0.1:8090/mcp")
        self.health_url = health_url or cfg.get("health_url", "http://127.0.0.1:8090/health")
        self.timeout = timeout or cfg.get("timeout_seconds", 60)
        self._req_id = 0

    def health(self) -> Dict[str, Any]:
        req = urllib.request.Request(self.health_url, method="GET")
        with urllib.request.urlopen(req, timeout=10) as resp:
            raw = resp.read().decode("utf-8")
            try:
                return json.loads(raw)
            except json.JSONDecodeError:
                return {"status": "ok", "raw": raw}

    def call_tool(self, name: str, arguments: Optional[Dict[str, Any]] = None) -> Any:
        self._req_id += 1
        args = dict(arguments or {})

        # 口径红线保护：GA4 渠道流量强制排除机器人，除非调用方显式指定
        if name == "get_traffic_performance" and "exclude_bots" not in args:
            args["exclude_bots"] = True

        payload = {
            "jsonrpc": "2.0",
            "id": self._req_id,
            "method": "tools/call",
            "params": {"name": name, "arguments": args},
        }
        body = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            self.endpoint,
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            envelope = json.loads(resp.read().decode("utf-8"))

        if "error" in envelope:
            raise RuntimeError(f"MCP error calling {name}: {envelope['error']}")

        result = envelope.get("result", {})
        content = result.get("content", [])
        if content and isinstance(content, list) and "text" in content[0]:
            text = content[0]["text"]
            try:
                return json.loads(text)
            except json.JSONDecodeError:
                return {"raw_text": text}
        return result

    # --- Shopify (美西经营日) ---
    def get_shopify_funnel(self, date_from: str, date_to: str, **kwargs: Any) -> Any:
        return self.call_tool("get_shopify_funnel", {"date_from": date_from, "date_to": date_to, **kwargs})

    def get_order_details(self, date_from: str, date_to: str, date_field: str = "la", **kwargs: Any) -> Any:
        return self.call_tool(
            "get_order_details",
            {"date_from": date_from, "date_to": date_to, "date_field": date_field, **kwargs},
        )

    def get_omnisend_performance(self, date_from: str, date_to: str, **kwargs: Any) -> Any:
        return self.call_tool(
            "get_omnisend_performance",
            {"date_from": date_from, "date_to": date_to, **kwargs},
        )

    def get_channel_spend_summary(self, date_from: str, date_to: str, include_gmv: bool = True, **kwargs: Any) -> Any:
        return self.call_tool(
            "get_channel_spend_summary",
            {"date_from": date_from, "date_to": date_to, "include_gmv": include_gmv, **kwargs},
        )

    def get_customer_history(self, **kwargs: Any) -> Any:
        return self.call_tool("get_customer_history", kwargs)

    def get_order_attribution(self, date_from: str, date_to: str, model: str = "last", **kwargs: Any) -> Any:
        return self.call_tool(
            "get_order_attribution",
            {"date_from": date_from, "date_to": date_to, "model": model, **kwargs},
        )

    # --- GA4 (美西经营日) ---
    def get_traffic_performance(self, date_from: str, date_to: str, exclude_bots: bool = True, **kwargs: Any) -> Any:
        return self.call_tool(
            "get_traffic_performance",
            {"date_from": date_from, "date_to": date_to, "exclude_bots": exclude_bots, **kwargs},
        )

    def get_landing_page_performance(self, date_from: str, date_to: str, **kwargs: Any) -> Any:
        return self.call_tool(
            "get_landing_page_performance",
            {"date_from": date_from, "date_to": date_to, **kwargs},
        )

    def get_product_funnel(self, date_from: str, date_to: str, **kwargs: Any) -> Any:
        return self.call_tool("get_product_funnel", {"date_from": date_from, "date_to": date_to, **kwargs})

    def get_sample_vs_formal(self, date_from: str, date_to: str, **kwargs: Any) -> Any:
        return self.call_tool("get_sample_vs_formal", {"date_from": date_from, "date_to": date_to, **kwargs})

    # --- Google Ads (香港互动日) ---
    def get_ad_performance(self, date_from: str, date_to: str, level: str = "campaign", **kwargs: Any) -> Any:
        return self.call_tool(
            "get_ad_performance",
            {"date_from": date_from, "date_to": date_to, "level": level, **kwargs},
        )

    def get_conversion_snapshots(self, **kwargs: Any) -> Any:
        return self.call_tool("get_conversion_snapshots", kwargs)

    def get_conversion_lag(self, **kwargs: Any) -> Any:
        return self.call_tool("get_conversion_lag", kwargs)

    def get_campaign_structure(self, **kwargs: Any) -> Any:
        return self.call_tool("get_campaign_structure", kwargs)

    def get_product_performance(self, date_from: str, date_to: str, **kwargs: Any) -> Any:
        return self.call_tool("get_product_performance", {"date_from": date_from, "date_to": date_to, **kwargs})

    def get_traffic_breakdown(self, dimension: str, **kwargs: Any) -> Any:
        return self.call_tool("get_traffic_breakdown", {"dimension": dimension, **kwargs})


def main() -> int:
    parser = argparse.ArgumentParser(description="Freshine MCP CLI 工具")
    parser.add_argument("--health", action="store_true", help="检查 MCP 服务健康状态")
    parser.add_argument("--tool", type=str, help="调用指定工具名称")
    parser.add_argument("--args", type=str, default="{}", help="JSON 格式工具参数")
    args = parser.parse_args()

    client = FreshineMCPClient()
    try:
        if args.health:
            print(json.dumps(client.health(), ensure_ascii=False, indent=2))
            return 0
        if args.tool:
            res = client.call_tool(args.tool, json.loads(args.args))
            print(json.dumps(res, ensure_ascii=False, indent=2))
            return 0
        parser.print_help()
        return 0
    except (urllib.error.URLError, RuntimeError, ValueError) as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
