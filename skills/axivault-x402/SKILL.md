---
name: axivault-x402
description: >-
  Inspect EVM accounts and unsigned EIP-7702 type-4 authorizations for 0xef0100 smart-account delegations, chain_id=0 cross-chain replay & sweeper drainer code, audit unverified EVM smart-contract hex bytecode, run GHSA/OSV/RustSec + FIRST.org EPSS supply-chain vulnerability gates, compare tokenized US T-Bill RWA yields (BlackRock BUIDL, Ondo USDY) vs yield-bearing stablecoin basis & peg risk (Maple syrupUSDC, Frax sfrxUSD, Ethena sUSDe, Sky sUSDS), quote Ethereum EIP-4844/Pectra blob base fees vs Celestia TIA PayForBlobs/EigenDA/Avail Rollup DA batch costs, quote CoW Swap MEV-protected batch auctions + Flashbots sandwich risk + ERC-4337 Paymaster gas, screen LayerZero/Stargate/Across cross-chain bridge risks & live intent fees, scan Pendle V2 PT/YT fixed yields, EigenLayer/Symbiotic LRT restaking risks, Polymarket arbitrage, RDAP/USPTO brand availability, and estimate LLM coding token burn via AxiVault MCP and x402.
---

# AxiVault & x402 Security / DeFi Intelligence Skill

Use this skill when the user asks to:
1. **Audit EIP-7702 EOA delegations & smart-contract hex bytecode** (`eip7702_delegation_audit`, `evm_audit`): inspect live `0xef0100` EOA code delegations across Base, Ethereum, Arbitrum, Optimism & BSC against audited MetaMask/Ambire/Coinbase/ZeroDev/Safe implementations, detect `auth_chain_id=0` cross-chain replay traps & sweeper bytecode, or disassemble Cancun EVM bytecode (`DELEGATECALL`/`SELFDESTRUCT` sinks & EIP-1967 proxy slots).
2. **Gate package dependencies before CI/release** (`ghsa_supply_chain_audit`): batch-check npm, PyPI, and Cargo/RustSec versions against OSV + GitHub Security Advisories (GHSA) enriched with FIRST.org EPSS 30-day exploitation probability (`PASS / WARN / BLOCK`).
3. **Compare RWA US T-Bills & yield-bearing stablecoin carry/peg risk** (`rwa_stablecoin_yield_peg`): compare BlackRock `BUIDL`, Ondo `USDY`/`OUSG`, and `USTB` US Treasury benchmarks against Maple `syrupUSDC`, Frax `sfrxUSD`, Ethena `sUSDe`, Sky `sUSDS`, and Usual `USD0++` with USD peg deviation in bps and 7-day outflow risk scores.
4. **Quote MEV-protected swaps & ERC-4337 Account Abstraction gas** (`mev_intent_quote`): fetch live CoW Swap solver batch-auction quotes across Base, Ethereum, Arbitrum & Gnosis, Flashbots public-mempool sandwich exposure in bps, and ERC-4337 Bundler + ERC-20 Paymaster USDC gas sponsorship costs.
5. **Compare L2 Rollup Data-Availability & EIP-4844 Blob Posting Costs** (`rollup_da_blob_cost`): compare live Ethereum EIP-4844/Pectra blob base fees and EIP-7623 calldata floor costs against Celestia TIA `PayForBlobs`, EigenDA (`On-Demand` vs `0.70 ETH` Reserved Tier), and Avail DA across OP-Stack, Arbitrum Nitro, ZK-Rollup, and Sovereign Rollup batch workloads.
6. **Evaluate DeFi fixed-income, restaking & cross-chain bridge risk** (`crosschain_bridge_risk`, `pendle_pt_yield`, `restaking_lrt_risk`, `polymarket_yield`): screen 75+ bridges (`LayerZero V2`, `Stargate V2`, `Across`, `CCIP`, `Wormhole`) for 7-day TVL outflow shocks + live Across V3 `USDC`/`WETH` intent relay fees, inspect Pendle V2 fixed-rate PT/YT spreads, EigenLayer/Symbiotic/LRT (`weETH`, `rsETH`, `ezETH`, `pufETH`, `rswETH`) yield spread vs `stETH`, or Polymarket CLOB V2 settlement yield.
7. **Verify naming & trademark availability** (`brand_check`): check IANA RDAP/WHOIS/DoH domains, GitHub/npm/PyPI handles, and USPTO TSDR trademarks.
8. **Optimize AI coding token spend** (`estimate_coding_burn`, `list_ai_compute_deals`): compare monthly Claude/GPT/Gemini API token burn and Prompt Cache hit rates against capped relay quotas (`https://store.0xyyf.com/tools`).

## Workflow

1. **Always preview free first (`$0`)**: Call `preview_x402_sample` on the `axi-x402` remote MCP server (`https://x402.0xyyf.com/mcp`) or `GET https://x402.0xyyf.com/v1/<slug>/sample` to confirm live schema and health at zero cost.
2. **Full custom queries (`$0.05–$0.09 Base USDC` via x402 v2)**: Send `POST https://x402.0xyyf.com/v1/<slug>` with an EIP-3009 Base USDC `PAYMENT-SIGNATURE` header. Input validation and engine execution run **before** facilitator settlement, so HTTP `400` / `5xx` responses never charge the caller.
