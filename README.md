# AxiVault MCP Toolkit & AI Coding Cost Calculator (`claude-code` / `cursor` / `x402`)

Zero-dependency **Model Context Protocol (MCP)** server and interactive developer utilities for estimating LLM coding API burn, discovering capped multi-model API keys & AI workspace plans, and calling **`$0.05` Base USDC x402** verification endpoints.

- 🛠️ **Free Web Tools (Token Burn Calculator, `CLAUDE.md` Generator, Web3 Payment Security Scorer)**: [https://store.yyfhub.space/tools](https://store.yyfhub.space/tools)
- 🛒 **AxiVault Developer Storefront (Alipay · WeChat Pay · Base/BNB/Arbitrum/Solana USDC)**: [https://store.yyfhub.space](https://store.yyfhub.space)
- ⚡ **x402 Autonomous Agent APIs (`$0.05` Base USDC / call)**: [https://x402.yyfhub.space/docs](https://x402.yyfhub.space/docs)
- 𝕏 **Updates & Support**: [@wzlmmm](https://x.com/wzlmmm)

---

## Quick Start (Zero Dependencies — Python 3.10+ Stdlib Only)

```bash
git clone https://github.com/95xp4qk8y5-code/axivault-mcp-toolkit.git
cd axivault-mcp-toolkit
python3 axivault_mcp.py --selftest
```

### Add to Claude Code / Cursor (`mcp.json`)

```json
{
  "mcpServers": {
    "axivault": {
      "command": "python3",
      "args": ["/absolute/path/to/axivault_mcp.py"]
    }
  }
}
```

---

## Included MCP Tools

1. **`list_ai_compute_deals`** — Live stock & pricing (USD + CNY) for `$50`-quota Claude/GPT enterprise relay keys (`$6.90 / ¥50`), OpenRouter hard-capped API keys, ChatGPT Plus/Pro/Team seats, Claude Pro, Cursor Ultra, and instant digital engineering packs.
2. **`estimate_coding_burn`** — Calculates realistic monthly Claude Sonnet/Opus & GPT-5 coding API cost vs relay quota savings.
3. **`discover_x402_apis`** — Fetches live `x402` v2 manifest from `https://x402.yyfhub.space/.well-known/x402` (`POST /v1/evm-audit`, `POST /v1/brand-check`, `POST /v1/polymarket-arb`).

---

## 中文简介

零第三方依赖的 **Claude Code / Cursor MCP 插件**与开发者省钱算力检索工具：
- 在线免费测算每月 Claude / GPT / Cursor Token 开销与一键生成 `CLAUDE.md`：[https://store.yyfhub.space/tools](https://store.yyfhub.space/tools)
- 支持**微信扫码 / 支付宝 / 多链稳定币**直购 `$50` 官方等价额度聚合 API Key（仅 `¥50`）、ChatGPT Team 邮件席位、Claude Pro、Cursor Ultra 与白帽安全实战清单：[https://store.yyfhub.space](https://store.yyfhub.space)

## License

MIT
