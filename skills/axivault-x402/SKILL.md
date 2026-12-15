---
name: axivault-x402
description: >-
  Run local zero-dependency Cancun/Pectra EVM & EIP-7702 bytecode disassembly, local MCP tool-poisoning & JSONL Base64 token-bloat scans, keyless OSV.dev + FIRST.org EPSS supply-chain vulnerability gates, SSRF-safe x402 HTTP 402 preflight verification, and 14 live x402 v2 DeFi & Web3 intelligence feeds (SparkLend/Kamino/Fluid/Euler/Morpho/Aave/Venus lending utilization-kink & borrow-supply carry arbitrage, Solana Sanctum/Jito/Marinade LST peg & epoch-unstake arbitrage, GMX V2 Arbitrum/Avalanche perp funding & basis carry, EIP-7702 smart-account delegation gate, RWA US T-Bill & stablecoin carry/peg risk, Ethereum EIP-4844/Celestia/EigenDA Rollup DA quotes, CoW Swap MEV & ERC-4337 Paymaster gas, LayerZero/Across bridge risk, Pendle V2 PT/YT yield, EigenLayer/Symbiotic LRT restaking risk, Polymarket CLOB arbitrage, and RDAP/USPTO brand availability).
---

# AxiVault Web3, EVM & MCP Security + x402 DeFi Intelligence Skill (`v2.2.0`)

Use this skill when the user asks to:
1. **Audit EVM bytecode, EIP-7702 delegations & MCP tool schemas locally (`$0`)**: call `audit_evm_bytecode_local`, `audit_mcp_tool_poisoning_local`, `audit_supply_chain_osv_epss_local`, or `preflight_x402_endpoint_local` via `axivault-mcp-toolkit` (`stdio`).
2. **Scan GMX V2 perpetual funding & delta-neutral basis carry** (`gmx_perp_funding_gm_yield`): compare Arbitrum & Avalanche GMX V2 long/short open-interest skew, adaptive funding rates, GM pool borrowing fees, net delta-neutral carry APY, and fee breakeven hold days.
3. **Inspect live on-chain EIP-7702 delegations & smart-contract bytecode** (`eip7702_delegation_audit`, `evm_audit`): verify `0xef0100` EOA delegations across Base, Ethereum, Arbitrum, Optimism & BSC against audited MetaMask/Ambire/Coinbase/ZeroDev/Safe implementations and detect `auth_chain_id=0` cross-chain replay or sweeper drainers.
4. **Compare RWA US T-Bills, Rollup DA costs, MEV quotes & DeFi yields** (`rwa_stablecoin_yield_peg`, `rollup_da_blob_cost`, `mev_intent_quote`, `crosschain_bridge_risk`, `pendle_pt_yield`, `restaking_lrt_risk`, `polymarket_yield`, `brand_check`).

## Workflow

1. **Run local auditors or free live previews first (`$0`)**: Use the 4 local `stdio` tools or call `preview_x402_sample` on `https://x402.0xyyf.com/mcp` (`GET https://x402.0xyyf.com/v1/<slug>/sample`).
2. **Full custom queries (`$0.05–$0.09 Base USDC` via x402 v2)**: Send `POST https://x402.0xyyf.com/v1/<slug>` with an EIP-3009 Base USDC `PAYMENT-SIGNATURE` header (input validation and engine execution run before settlement, so HTTP `400`/`5xx` never charges the caller).
