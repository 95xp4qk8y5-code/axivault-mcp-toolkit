# <img src="https://x402.0xyyf.com/logo.svg" alt="AxiVault x402 Logo" width="36" height="36" valign="middle" /> AxiVault Web3, EVM & MCP Security + x402 DeFi Intelligence MCP (`v2.2.0`)

[![measured by brick.blue](https://brick.blue/api/v1/agents/f0d19420b4cb9e5e/badge.svg)](https://brick.blue/agent/f0d19420b4cb9e5e?ref=badge) [![nohumans status](https://nohumans.directory/badge/c4b8c6bf-178.svg)](https://nohumans.directory/l/c4b8c6bf-178) [![allagents verified](https://img.shields.io/badge/allagents.app-MCP_%C2%B7_A2A_%C2%B7_x402_%C2%B7_keeper_%E2%9C%93-0f766e)](https://allagents.app/agent/axi-security-supply-chain-defi-yield-x402-mcp)

Zero-dependency **Python 3.10+ Model Context Protocol (MCP) server & Google Antigravity Plugin** combining **4 standalone local/keyless security engines** (`stdio`) with **14 remote Streamable-HTTP x402 v2 DeFi & Web3 intelligence APIs** (`https://x402.0xyyf.com/mcp`, `98/100 A+` on AgentGrade, canonical project logo: [`https://x402.0xyyf.com/logo.svg`](https://x402.0xyyf.com/logo.svg) / [`logo.png`](https://x402.0xyyf.com/logo.png)):

- 🛡️ **4 Standalone Local & Keyless Security Tools (`stdio`, `0` API keys, `$0` cost)**:
  1. `audit_evm_bytecode_local` — Pure-stdlib Cancun/Pectra EVM bytecode disassembler: detects 23-byte `0xef0100` EIP-7702 EOA delegations, extracts EIP-1967 proxy slots & 4-byte selectors, and flags `SELFDESTRUCT`, `DELEGATECALL`, `CALLCODE`, and `ORIGIN` sinks.
  2. `audit_mcp_tool_poisoning_local` — Offline MCP `tools/list` & `.jsonl` transcript security scanner: catches invisible zero-width/bidi Unicode, `<IMPORTANT>` prompt-injection overrides, `~/.ssh` / `.env` credential exfiltration sinks, and inline Base64 image context bloat.
  3. `audit_supply_chain_osv_epss_local` — Keyless OSV.dev + FIRST.org EPSS 30-day exploitability gate for `npm`, `PyPI`, `Cargo (crates.io)`, `Go`, and `Maven`.
  4. `preflight_x402_endpoint_local` — SSRF-safe HTTP 402 `PAYMENT-REQUIRED` v1/v2 quote & EIP-712 `payTo`/price/CAIP-2 verifier before any agent wallet authorizes USDC payment.
- ⚡ **Remote Streamable-HTTP x402 MCP (`https://x402.0xyyf.com/mcp`)**: `14` live institutional DeFi & security feeds (`$0.05–$0.09 Base USDC/call`, plus **100% free `$0` `preview_x402_sample` live previews** across every engine).
- 🛠️ **11 Free Browser-Local Developer & Web3 Tools**: [https://store.0xyyf.com/tools](https://store.0xyyf.com/tools) ([Cursor/Claude Region 403 BYOK Fixer](https://store.0xyyf.com/tools/cursor-claude-region-403-fixer) · [Claude/Codex 429 Rate Limit Fixer](https://store.0xyyf.com/tools/claude-codex-429-rate-limit-fixer) · [JSONL Base64 & MCP Poisoning Auditor](https://store.0xyyf.com/tools/claude-jsonl-session-auditor) · [MCP Token Bloat Auditor](https://store.0xyyf.com/tools/mcp-token-bloat-auditor) · [Claude Prompt Cache Diagnostic](https://store.0xyyf.com/tools/claude-prompt-cache-calculator) · [Rollup Blob DA Calculator](https://store.0xyyf.com/tools/rollup-blob-da-calculator) · [MEV Slippage Shield](https://store.0xyyf.com/tools/mev-slippage-shield))

---

## Quick Start (`0` API Keys Required)

### Option A — Run Locally via `uvx` Directly from GitHub (`Python 3.10+` stdlib only)
```bash
uvx --from git+https://github.com/95xp4qk8y5-code/axivault-mcp-toolkit axivault-mcp-toolkit --selftest
```

```json
{
  "mcpServers": {
    "axivault-security": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/95xp4qk8y5-code/axivault-mcp-toolkit",
        "axivault-mcp-toolkit"
      ]
    }
  }
}
```

### Option B — Zero-Install Remote Streamable HTTP (`https://x402.0xyyf.com/mcp`)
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

### Option C — Google Antigravity Plugin (`agy`)
```bash
agy plugin install https://github.com/95xp4qk8y5-code/axivault-mcp-toolkit
```

---

## 14 Remote x402 v2 Endpoints (`https://x402.0xyyf.com`, Free `/sample` on Every Route)

1. **`defi_lending_kink_arb` (`$0.09 USDC`)** — Live supply/borrow APYs, utilization-kink jump (`>=88%`) & `100%` illiquidity-freeze alerts, max LTV leverage loops, and cross-protocol borrow-vs-supply carry spreads across SparkLend, Kamino Lend (Solana), Fluid, Euler V2, Morpho Blue, Aave V3, Compound V3, and Venus (`$35B+` TVL across `534+` institutional pools).
2. **`solana_lst_peg_arb` (`$0.09 USDC`)** — Real-time Solana mainnet SPL Stake Pool, Sanctum Infinity (`INF`), `JitoSOL`, `mSOL`, and `jupSOL` binary redemption NAV vs live Orca/Raydium/Meteora DEX spot prices, peg discount spreads in bps, staking APYs, and epoch-unstake arbitrage verdicts.
3. **`gmx_perp_funding_gm_yield` (`$0.09 USDC`)** — Live GMX V2 Arbitrum & Avalanche perpetual open-interest skew, adaptive funding & GM pool borrowing rates, delta-neutral spot/short-perp carry APY, round-trip fee breakeven days, and `0–100` squeeze risk scores.
4. **`eip7702_delegation_audit` (`$0.09 USDC`)** — Live on-chain EIP-7702 (`0xef0100`) EOA code-delegation inspector across Base, Ethereum, Arbitrum, Optimism & BSC, `auth_chain_id=0` cross-chain replay detector, audited smart-account allowlist (`MetaMask`, `Ambire`, `Coinbase`, `ZeroDev`, `Safe`), and sweeper drainer opcode gate.
5. **`evm_audit` (`$0.05 USDC`)** — Cancun EVM hex bytecode disassembler, 4-byte selector/signature resolver, EIP-1967 proxy slot extractor, and bounded ABI execution probes.
6. **`ghsa_supply_chain_audit` (`$0.08 USDC`)** — Batch OSV + GitHub Security Advisories (GHSA) + Cargo/RustSec/npm/PyPI scanner enriched with FIRST.org EPSS 30-day exploitation probabilities (`PASS / WARN / BLOCK`).
7. **`rwa_stablecoin_yield_peg` (`$0.09 USDC`)** — Live tokenized US T-Bill RWA yields (`BlackRock BUIDL`, `Ondo USDY`/`OUSG`, `USTB`) vs delta-neutral & credit stablecoin wrappers (`Ethena sUSDe`, `Maple syrupUSDC`, `Sky sUSDS`, `Frax sfrxUSD`), USD peg deviation in bps, and 7-day outflow risk scores.
8. **`mev_intent_quote` (`$0.09 USDC`)** — Live CoW Swap MEV-protected solver batch-auction quotes across Base, Ethereum, Arbitrum & Gnosis, Flashbots sandwich exposure in bps, and ERC-4337 Bundler + Paymaster USDC gas sponsorship costs.
9. **`rollup_da_blob_cost` (`$0.09 USDC`)** — Live Ethereum EIP-4844/Pectra blob base fees, EIP-7623 calldata floor costs, and 30-day Rollup Data-Availability quotes across Ethereum Blobs, Celestia TIA `PayForBlobs`, EigenDA, and Avail DA.
10. **`restaking_lrt_risk` (`$0.09 USDC`)** — EigenLayer, Symbiotic, Babylon & Liquid Restaking Token (`weETH`, `rsETH`, `ezETH`, `pufETH`, `rswETH`) AVS yield spread vs Lido `stETH` + 7-day TVL outflow shock alerts.
11. **`crosschain_bridge_risk` (`$0.09 USDC`)** — LayerZero V2, Stargate V2, Across, CCIP & Wormhole cross-chain bridge 7-day TVL outflow shock alerts + live Across V3 `USDC`/`WETH` intent relay fee quotes.
12. **`pendle_pt_yield` (`$0.08 USDC`)** — Multi-chain Pendle V2 fixed-rate PT & YT implied yield carry scanner across Ethereum, Arbitrum, Base, and Sonic.
13. **`polymarket_yield` (`$0.05 USDC`)** — Polymarket CLOB V2 parabolic-fee Dutch-Book arbitrage & near-certain settlement yield scanner.
14. **`brand_check` (`$0.05 USDC`)** — Authoritative IANA RDAP + WHOIS + DoH domain availability, developer handles, and live USPTO TSDR trademark status.

## License

MIT
