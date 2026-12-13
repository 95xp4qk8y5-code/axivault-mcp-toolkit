# AxiVault & x402 Security/DeFi Intelligence MCP (`io.github.95xp4qk8y5-code/axivault-mcp-toolkit`)

[![measured by brick.blue](https://brick.blue/api/v1/agents/f0d19420b4cb9e5e/badge.svg)](https://brick.blue/agent/f0d19420b4cb9e5e?ref=badge) [![nohumans status](https://nohumans.directory/badge/c4b8c6bf-178.svg)](https://nohumans.directory/l/c4b8c6bf-178) [![allagents verified](https://img.shields.io/badge/allagents.app-MCP_%C2%B7_A2A_%C2%B7_x402_%C2%B7_keeper_%E2%9C%93-0f766e)](https://allagents.app/agent/axi-security-supply-chain-defi-yield-x402-mcp)

Zero-dependency **Google Antigravity Plugin (`plugin.json` + `SKILL.md`) & Model Context Protocol (MCP)** server (local `stdio` + zero-install remote Streamable HTTP at `https://x402.0xyyf.com/mcp`) for EIP-7702 (`0xef0100`) smart-account delegation & sweeper drainer security gating, Cancun EVM bytecode security auditing, GHSA/OSV/RustSec + FIRST.org EPSS supply-chain gating, tokenized US T-Bill RWA & yield-bearing stablecoin carry/peg risk (`BUIDL`, `USDY`, `syrupUSDC`, `sfrxUSD`, `sUSDe`, `sUSDS`), Ethereum EIP-4844/Pectra blob vs Celestia TIA PayForBlobs/EigenDA/Avail Rollup DA cost quotes, CoW Swap MEV-protected batch-auction quotes + Flashbots sandwich risk + ERC-4337 Bundler/Paymaster gas estimation, LayerZero V2/Stargate V2/Across cross-chain bridge risk & live intent relay fee quotes, EigenLayer/Symbiotic LRT restaking risk, Pendle V2 fixed-rate PT/YT yield, Polymarket CLOB V2 arbitrage, RDAP/USPTO brand verification, and LLM coding API cost optimization.

- ⚡ **Remote Streamable HTTP MCP**: `https://x402.0xyyf.com/mcp` (`tools/list` + `preview_x402_sample` free `$0`, custom x402 v2 Base USDC `$0.05–$0.09/call`, 98/100 `A+` on AgentGrade)
- 📖 **x402 API Docs & Live Free Samples**: [https://x402.0xyyf.com/docs](https://x402.0xyyf.com/docs) · [Pricing](https://x402.0xyyf.com/pricing)
- 🛠️ **Free Web Developer Tools (MCP Context Bloat & Extra Usage 5m Cache-TTL Spiral Auditor, Claude Code Prompt Cache Black-Hole & `spawn npx ENOENT` Fixer, Token Burn Calculator, MCP `.mcp.json` Validator & Codex TOML Converter, Rollup EIP-4844 Blob vs Celestia/EigenDA Cost Calculator, EVM MEV Slippage & Flashbots Shield, `CLAUDE.md` Generator, Web3 Payment Security Scorer)**: [https://store.0xyyf.com/tools](https://store.0xyyf.com/tools) · [MCP Token Bloat Auditor](https://store.0xyyf.com/tools/mcp-token-bloat-auditor) · [Prompt Cache Diagnostic](https://store.0xyyf.com/tools/claude-prompt-cache-calculator) · [Rollup DA Calculator](https://store.0xyyf.com/tools/rollup-blob-da-calculator) · [MEV Shield](https://store.0xyyf.com/tools/mev-slippage-shield) · [MCP Validator](https://store.0xyyf.com/tools/mcp-config-validator)
- 🛒 **AxiVault Developer Storefront (`¥16.8 / $4.90` for `$15` Quota Card · Alipay · WeChat Pay · Base/BNB/Arbitrum/Solana USDC)**: [https://store.0xyyf.com](https://store.0xyyf.com)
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
      "url": "https://x402.0xyyf.com/mcp"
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
1. **`list_ai_compute_deals`** — Live stock & pricing (USD + CNY) for `$15` Instant Quota Cards (`¥16.8`), `$50`-quota Claude/GPT relay keys (`$6.90 / ¥50`), OpenRouter capped keys, and developer packs.
2. **`estimate_coding_burn`** — Estimates monthly Claude Code / Cursor / GPT-5 token API spend vs relay quota savings.
3. **`discover_x402_apis`** — Fetches live `x402` v2 manifest (`11` endpoints on Base `eip155:8453` USDC).
4. **`preview_x402_sample`** — Runs live `$0` sample previews of any `x402.0xyyf.com` security or DeFi endpoint.

### Remote `https://x402.0xyyf.com/mcp` (`streamable-http`, x402 Base USDC)
1. **`eip7702_delegation_audit` (`$0.09 USDC`)** — Live on-chain EIP-7702 (`0xef0100`) EOA code-delegation inspector across Base, Ethereum, Arbitrum, Optimism & BSC, `auth_chain_id=0` cross-chain replay detector, audited smart-account allowlist (`MetaMask`, `Ambire`, `Coinbase`, `ZeroDev`, `Safe`, `ERC-4337 v0.8`), and sweeper drainer opcode gate.
2. **`evm_audit` (`$0.05 USDC`)** — Cancun EVM hex bytecode disassembler, 4-byte selector/signature resolver, EIP-1967 proxy slot extractor, and bounded ABI execution probes.
3. **`ghsa_supply_chain_audit` (`$0.08 USDC`)** — Batch OSV + GitHub Security Advisories (GHSA) + Cargo/RustSec/npm/PyPI scanner enriched with FIRST.org EPSS 30-day exploitation probabilities (`PASS / WARN / BLOCK`).
4. **`rwa_stablecoin_yield_peg` (`$0.09 USDC`)** — Live tokenized US T-Bill RWA yields (`BlackRock BUIDL`, `Ondo USDY`/`OUSG`, `USTB`) vs delta-neutral & credit stablecoin wrappers (`Ethena sUSDe`, `Maple syrupUSDC`, `Sky sUSDS`, `Frax sfrxUSD`, `Usual USD0++`), USD peg deviation in bps, and 7-day outflow risk scores.
5. **`mev_intent_quote` (`$0.09 USDC`)** — Live CoW Swap MEV-protected solver batch-auction quotes across Base, Ethereum, Arbitrum & Gnosis, Flashbots public-mempool sandwich exposure in bps, and ERC-4337 Bundler + Paymaster USDC gas sponsorship costs.
6. **`rollup_da_blob_cost` (`$0.09 USDC`)** — Live Ethereum EIP-4844/Pectra blob base fees, EIP-7623 calldata floor costs, and per-batch + 30-day Rollup Data-Availability quotes across Ethereum Blobs, Celestia TIA `PayForBlobs`, EigenDA, and Avail DA.
7. **`restaking_lrt_risk` (`$0.09 USDC`)** — EigenLayer, Symbiotic, Babylon & Liquid Restaking Token (`weETH`, `rsETH`, `ezETH`, `pufETH`, `rswETH`) AVS yield spread vs Lido `stETH` + 7-day TVL outflow shock alerts.
8. **`crosschain_bridge_risk` (`$0.09 USDC`)** — LayerZero V2, Stargate V2, Across, CCIP & Wormhole cross-chain bridge 7-day TVL outflow shock alerts, deterministic `0–100` risk scores across `75+` bridges, and live Across V3 `USDC`/`WETH` intent relay fee & fill-time quotes.
9. **`pendle_pt_yield` (`$0.08 USDC`)** — Multi-chain Pendle V2 fixed-rate PT & YT implied yield carry scanner across Ethereum, Arbitrum, Base, and Sonic.
10. **`polymarket_yield` (`$0.05 USDC`)** — Polymarket CLOB V2 parabolic-fee Dutch-Book arbitrage & near-certain settlement yield scanner.
11. **`brand_check` (`$0.05 USDC`)** — Authoritative IANA RDAP + WHOIS + DoH domain availability, developer handles, and live USPTO TSDR trademark status.

---

## 中文简介

零第三方依赖的 **Claude Code / Cursor / Codex / T3 Code MCP 插件**（支持远程免安装 Streamable HTTP `https://x402.0xyyf.com/mcp` 与本地 Python `stdio`）：
- 在线免费测算 Claude Code `Prompt Cache` 缓存失效额度黑洞、修复 `spawn npx ENOENT`、测算每月 Token 开销与生成 `CLAUDE.md`：[https://store.0xyyf.com/tools](https://store.0xyyf.com/tools)
- 支持**微信扫码 / 支付宝 / 多链稳定币**直购 `¥16.8` (`$15` 满血额度尝鲜卡)、`¥50` 官方 `$50` 等价额度聚合 Key 与白帽安全实战清单：[https://store.0xyyf.com](https://store.0xyyf.com)

## License

MIT
