# AxiVault & x402 Security/DeFi Intelligence MCP (`io.github.95xp4qk8y5-code/axivault-mcp-toolkit`)

[![measured by brick.blue](https://brick.blue/api/v1/agents/f0d19420b4cb9e5e/badge.svg)](https://brick.blue/agent/f0d19420b4cb9e5e?ref=badge) [![nohumans status](https://nohumans.directory/badge/b50d596b-cbd.svg)](https://nohumans.directory/l/b50d596b-cbd)

Zero-dependency **Google Antigravity Plugin (`plugin.json` + `SKILL.md`) & Model Context Protocol (MCP)** server (local `stdio` + zero-install remote Streamable HTTP at `https://x402.yyfhub.space/mcp`) for Cancun EVM bytecode security auditing, GHSA/OSV/RustSec + FIRST.org EPSS supply-chain gating, Ethereum EIP-4844/Pectra blob vs Celestia TIA PayForBlobs/EigenDA/Avail Rollup DA cost quotes, CoW Swap MEV-protected batch-auction quotes + Flashbots sandwich risk + ERC-4337 Bundler/Paymaster gas estimation, LayerZero V2/Stargate V2/Across cross-chain bridge risk & live intent relay fee quotes, EigenLayer/Symbiotic LRT restaking risk, Pendle V2 fixed-rate PT/YT yield, Polymarket CLOB V2 arbitrage, RDAP/USPTO brand verification, and LLM coding API cost optimization.

- ⚡ **Remote Streamable HTTP MCP**: `https://x402.yyfhub.space/mcp` (`tools/list` + `preview_x402_sample` free `$0`, custom x402 v2 Base USDC `$0.05–$0.09/call`, 98/100 `A+` on AgentGrade)
- 📖 **x402 API Docs & Live Free Samples**: [https://x402.yyfhub.space/docs](https://x402.yyfhub.space/docs) · [Pricing](https://x402.yyfhub.space/pricing)
- 🛠️ **Free Web Developer Tools (Token Burn Calculator, MCP `.mcp.json` Validator & Codex TOML Converter, Rollup EIP-4844 Blob vs Celestia/EigenDA Cost Calculator, EVM MEV Slippage & Flashbots Shield, `CLAUDE.md` Generator, Web3 Payment Security Scorer)**: [https://store.yyfhub.space/tools](https://store.yyfhub.space/tools) · [Rollup DA Calculator](https://store.yyfhub.space/tools/rollup-blob-da-calculator) · [MEV Shield](https://store.yyfhub.space/tools/mev-slippage-shield) · [MCP Validator](https://store.yyfhub.space/tools/mcp-config-validator)
- 🛒 **AxiVault Developer Storefront (`¥16.8 / $4.90` for `$15` Quota Card · Alipay · WeChat Pay · Base/BNB/Arbitrum/Solana USDC)**: [https://store.yyfhub.space](https://store.yyfhub.space)
- 📦 **Official MCP Registry**: `io.github.95xp4qk8y5-code/axivault-mcp-toolkit`

---

## Connect in 10 Seconds

### Google Antigravity (`agy` CLI / Antigravity 2.0 Desktop & IDE)
```bash
agy plugin install https://github.com/95xp4qk8y5-code/axivault-mcp-toolkit
```
Installs `plugin.json`, `mcp_config.json` (`axi-x402` remote Streamable HTTP MCP), and `skills/axivault-x402/SKILL.md` (`$0` live sample previews + pre-validated x402 workflows).

### Option A — Remote Streamable HTTP (`0` install)
```json
{
  "mcpServers": {
    "axi-x402": {
      "type": "streamable-http",
      "url": "https://x402.yyfhub.space/mcp"
    }
  }
}
```

### Option B — Local Zero-Dependency Python `stdio` (`Python 3.10+` stdlib only)
```bash
git clone https://github.com/95xp4qk8y5-code/axivault-mcp-toolkit.git
cd axivault-mcp-toolkit
python3 axivault_mcp.py --selftest
```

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

## Included Tools

### Local `axivault_mcp.py` (`stdio`, 100% Free)
1. **`list_ai_compute_deals`** — Live stock & pricing (USD + CNY) for `$5` Trial API Keys, `$50`-quota Claude/GPT relay keys (`$6.90 / ¥50`), OpenRouter capped keys, and developer packs.
2. **`estimate_coding_burn`** — Estimates monthly Claude Code / Cursor / GPT-5 token API spend vs relay quota savings.
3. **`discover_x402_apis`** — Fetches live `x402` v2 manifest (`9` endpoints on Base `eip155:8453` USDC).
4. **`preview_x402_sample`** — Runs live `$0` sample previews of any `x402.yyfhub.space` security or DeFi endpoint.

### Remote `https://x402.yyfhub.space/mcp` (`streamable-http`, x402 Base USDC)
1. **`evm_audit` (`$0.05 USDC`)** — Cancun EVM hex bytecode disassembler, 4-byte selector/signature resolver, EIP-1967 proxy slot extractor, and bounded ABI execution probes.
2. **`ghsa_supply_chain_audit` (`$0.08 USDC`)** — Batch OSV + GitHub Security Advisories (GHSA) + Cargo/RustSec/npm/PyPI scanner enriched with FIRST.org EPSS 30-day exploitation probabilities (`PASS / WARN / BLOCK`).
3. **`mev_intent_quote` (`$0.09 USDC`)** — Live CoW Swap MEV-protected solver batch-auction quotes across Base, Ethereum, Arbitrum & Gnosis, Flashbots public-mempool sandwich exposure in bps, and ERC-4337 Bundler + Paymaster USDC gas sponsorship costs.
4. **`rollup_da_blob_cost` (`$0.09 USDC`)** — Live Ethereum EIP-4844/Pectra blob base fees, EIP-7623 calldata floor costs, and per-batch + 30-day Rollup Data-Availability quotes across Ethereum Blobs, Celestia TIA `PayForBlobs`, EigenDA, and Avail DA.
5. **`restaking_lrt_risk` (`$0.09 USDC`)** — EigenLayer, Symbiotic, Babylon & Liquid Restaking Token (`weETH`, `rsETH`, `ezETH`, `pufETH`, `rswETH`) AVS yield spread vs Lido `stETH` + 7-day TVL outflow shock alerts.
6. **`crosschain_bridge_risk` (`$0.09 USDC`)** — LayerZero V2, Stargate V2, Across, CCIP & Wormhole cross-chain bridge 7-day TVL outflow shock alerts, deterministic `0–100` risk scores across `75+` bridges, and live Across V3 `USDC`/`WETH` intent relay fee & fill-time quotes.
7. **`pendle_pt_yield` (`$0.08 USDC`)** — Multi-chain Pendle V2 fixed-rate PT & YT implied yield carry scanner across Ethereum, Arbitrum, Base, and Sonic.
8. **`polymarket_yield` (`$0.05 USDC`)** — Polymarket CLOB V2 parabolic-fee Dutch-Book arbitrage & near-certain settlement yield scanner.
9. **`brand_check` (`$0.05 USDC`)** — Authoritative IANA RDAP + WHOIS + DoH domain availability, developer handles, and live USPTO TSDR trademark status.

---

## 中文简介

零第三方依赖的 **Claude Code / Cursor / T3 Code MCP 插件**（支持远程免安装 Streamable HTTP `https://x402.yyfhub.space/mcp` 与本地 Python `stdio`）：
- 在线免费测算每月 Claude / GPT / Cursor Token 开销与一键生成 `CLAUDE.md`：[https://store.yyfhub.space/tools](https://store.yyfhub.space/tools)
- 支持**微信扫码 / 支付宝 / 多链稳定币**直购 `$5` 体验 API Key、`¥50` 官方 `$50` 等价额度聚合 Key 与白帽安全实战清单：[https://store.yyfhub.space](https://store.yyfhub.space)

## License

MIT
