#!/usr/bin/env python3
"""
AxiVault Zero-Dependency MCP Server & CLI for Claude Code, Cursor, and Autonomous Agents.
Live catalog & savings discovery for https://store.0xyyf.com + x402 API discovery for https://x402.0xyyf.com.
"""
from __future__ import annotations

import json
import sys
import urllib.request
from typing import Any

STORE_ORIGIN = "https://store.0xyyf.com"
X402_ORIGIN = "https://x402.0xyyf.com"
UA = "AxiVault-MCP/1.8 (+https://store.0xyyf.com)"
SAMPLE_ROUTES = (
    "eip7702-delegation-audit",
    "evm-audit",
    "ghsa-supply-chain-audit",
    "rwa-stablecoin-yield-peg",
    "restaking-lrt-risk",
    "crosschain-bridge-risk",
    "mev-intent-quote",
    "rollup-da-blob-cost",
    "pendle-pt-yield",
    "polymarket-yield",
    "brand-check",
)


def _get_json(url: str) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


def tool_list_ai_compute_deals(category: str = "all") -> dict[str, Any]:
    data = _get_json(f"{STORE_ORIGIN}/api/catalog")
    items = data.get("items") or []
    if category and category != "all":
        items = [x for x in items if x.get("category") == category]
    compact = [
        {
            "sku_id": x["sku_id"],
            "title_en": x["title_en"],
            "title_zh": x["title_zh"],
            "price_usd": x["price_usd"],
            "price_cny": x["price_cny"],
            "in_stock": x.get("in_stock", True),
            "checkout_url": f"{STORE_ORIGIN}/p/{x['slug']}",
        }
        for x in items
    ]
    return {
        "storefront": STORE_ORIGIN,
        "free_tools_url": f"{STORE_ORIGIN}/tools",
        "payment_rails": ["alipay_cny", "wechat_cny", "base_usdc", "bsc_usdt", "arb_usdc", "sol_usdc"],
        "count": len(compact),
        "items": compact,
    }


def tool_estimate_coding_burn(daily_turns: int = 60, avg_context_k: int = 32, days_per_month: int = 22) -> dict[str, Any]:
    in_m = (daily_turns * (avg_context_k * 0.55) * days_per_month) / 1000.0
    out_m = (daily_turns * 1.4 * days_per_month) / 1000.0
    official_usd = round(max(8.0, in_m * 4.2 + out_m * 18.0), 2)
    relay_equiv_usd = round(official_usd * (6.90 / 50.0), 2)
    return {
        "estimated_official_api_usd_per_month": official_usd,
        "axivault_50usd_relay_equivalent_usd": relay_equiv_usd,
        "estimated_savings_pct": round((1.0 - relay_equiv_usd / official_usd) * 100, 1),
        "trial_15usd_card_url": f"{STORE_ORIGIN}/p/axirelay-15usd-redeem-code",
        "recommended_url": f"{STORE_ORIGIN}/p/claude-gpt-50usd-relay-key",
        "calculator_ui": f"{STORE_ORIGIN}/tools",
    }


def tool_discover_x402_apis() -> dict[str, Any]:
    manifest = _get_json(f"{X402_ORIGIN}/.well-known/x402")
    return {
        "x402_origin": X402_ORIGIN,
        "docs_url": f"{X402_ORIGIN}/docs",
        "pricing_url": f"{X402_ORIGIN}/pricing",
        "skill_md": f"{X402_ORIGIN}/skill.md",
        "manifest": manifest,
    }


def tool_preview_x402_sample(endpoint: str = "ghsa-supply-chain-audit") -> dict[str, Any]:
    slug = endpoint.strip().strip("/").removeprefix("v1/")
    if slug not in SAMPLE_ROUTES:
        raise ValueError(f"Unsupported endpoint '{slug}'. Choose one of: {', '.join(SAMPLE_ROUTES)}")
    sample_data = _get_json(f"{X402_ORIGIN}/v1/{slug}/sample")
    return {
        "sample_endpoint": f"{X402_ORIGIN}/v1/{slug}/sample",
        "paid_full_endpoint": f"{X402_ORIGIN}/v1/{slug}",
        "data": sample_data,
    }


_READONLY_ANNOTATIONS = {
    "readOnlyHint": True,
    "destructiveHint": False,
    "idempotentHint": True,
    "openWorldHint": True,
}

TOOLS_SCHEMA = [
    {
        "name": "list_ai_compute_deals",
        "title": "List In-Stock AI API & Compute Deals",
        "description": "Returns live in-stock AI subscriptions, $15/$50 Claude/GPT/Gemini relay quota cards, capped OpenRouter keys, and developer packs with USD/CNY pricing. Use this when comparing AI coding compute prices or finding instant Alipay, WeChat Pay, or USDC API credits.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "category": {
                    "type": "string",
                    "description": "Filter by category: all, api, chatgpt, claude, gemini, proxy",
                    "default": "all",
                }
            },
        },
        "annotations": {"title": "List In-Stock AI API & Compute Deals", **_READONLY_ANNOTATIONS},
    },
    {
        "name": "estimate_coding_burn",
        "title": "Estimate Monthly LLM Coding Token Spend",
        "description": "Returns monthly Claude Code, Cursor, or Codex token spend estimates versus discounted relay quota cards. Use this when evaluating whether a $200/month Pro/Max subscription or pay-as-you-go API quota is cheaper.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "daily_turns": {"type": "integer", "default": 60},
                "avg_context_k": {"type": "integer", "default": 32},
                "days_per_month": {"type": "integer", "default": 22},
            },
        },
        "annotations": {"title": "Estimate Monthly LLM Coding Token Spend", **_READONLY_ANNOTATIONS},
    },
    {
        "name": "discover_x402_apis",
        "title": "Discover x402 DeFi Yield & Security APIs",
        "description": "Returns the live x402 v2 manifest for 11 Base USDC endpoints covering EIP-7702 smart-account delegation & sweeper drainer security gate, RWA T-Bill & yield-bearing stablecoin basis/peg risk (BUIDL/USDY/syrupUSDC/sfrxUSD/sUSDe/sUSDS), EIP-4844/Celestia/EigenDA/Avail Rollup DA batch quotes, CoW Swap/Flashbots MEV & ERC-4337 Paymaster gas quotes, LayerZero/Stargate/Across cross-chain bridge risk, Pendle PT/YT yield, EigenLayer/Symbiotic restaking risk, Polymarket CLOB arbitrage, Cancun EVM bytecode audit, GHSA+EPSS supply-chain gate, and USPTO/RDAP brand checks. Use this when discovering pay-per-call DeFi or security feeds.",
        "inputSchema": {"type": "object", "properties": {}},
        "annotations": {"title": "Discover x402 DeFi Yield & Security APIs", **_READONLY_ANNOTATIONS},
    },
    {
        "name": "preview_x402_sample",
        "title": "Run Free DeFi & Security Sample Preview",
        "description": "Returns a free live sample JSON feed from any Axi x402 security (EIP-7702 Smart-Account Delegation & Sweeper Drainer Gate, Cancun EVM bytecode, GHSA+EPSS, RDAP brand) or DeFi yield/execution/infra (RWA T-Bill & Yield-Bearing Stablecoin Basis/Peg Risk, Rollup EIP-4844 Blob & Celestia/EigenDA DA Cost, CoW Swap MEV & ERC-4337 Paymaster Gas, Pendle, Polymarket, Restaking LRT, Cross-Chain Bridge Risk) endpoint. Use this when previewing live EIP-7702 delegation status, market yields, T-Bill spreads, L2 blob DA fees, CoW Swap quotes, or vulnerability output at zero cost.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "endpoint": {
                    "type": "string",
                    "enum": list(SAMPLE_ROUTES),
                    "default": "pendle-pt-yield",
                }
            },
        },
        "annotations": {"title": "Run Free DeFi & Security Sample Preview", **_READONLY_ANNOTATIONS},
    },
]


def handle_rpc(msg: dict[str, Any]) -> dict[str, Any] | None:
    method = msg.get("method")
    req_id = msg.get("id")
    params = msg.get("params") or {}

    if method in ("notifications/initialized", "initialized"):
        return None
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}, "resources": {}, "prompts": {}},
                "serverInfo": {"name": "axivault-mcp", "version": "1.8.0"},
            },
        }
    if method == "resources/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"resources": []}}
    if method == "prompts/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"prompts": []}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS_SCHEMA}}
    if method == "tools/call":
        tname = params.get("name")
        args = params.get("arguments") or {}
        try:
            if tname == "list_ai_compute_deals":
                out = tool_list_ai_compute_deals(str(args.get("category") or "all"))
            elif tname == "estimate_coding_burn":
                out = tool_estimate_coding_burn(
                    int(args.get("daily_turns", 60)),
                    int(args.get("avg_context_k", 32)),
                    int(args.get("days_per_month", 22)),
                )
            elif tname == "discover_x402_apis":
                out = tool_discover_x402_apis()
            elif tname == "preview_x402_sample":
                out = tool_preview_x402_sample(str(args.get("endpoint") or "ghsa-supply-chain-audit"))
            else:
                return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Unknown tool: {tname}"}}
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False, indent=2)}]},
            }
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"isError": True, "content": [{"type": "text", "text": f"Error: {exc}"}]},
            }
    if req_id is not None:
        return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Unsupported method: {method}"}}
    return None


def main() -> int:
    if "--selftest" in sys.argv:
        deals = tool_list_ai_compute_deals("api")
        burn = tool_estimate_coding_burn()
        x402 = tool_discover_x402_apis()
        print(f"SELFTEST_OK | api_skus={deals['count']} | est_save={burn['estimated_savings_pct']}% | x402_ver={x402['manifest'].get('x402Version')}")
        return 0

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
            resp = handle_rpc(req)
            if resp is not None:
                sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
                sys.stdout.flush()
        except Exception:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
