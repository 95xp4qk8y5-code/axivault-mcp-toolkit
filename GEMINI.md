# AxiVault Security, Supply-Chain, BTCfi & DeFi Intelligence (`axivault-mcp-toolkit` `v3.3.0`)

You have access to the `axivault` Streamable-HTTP MCP server (`https://x402.0xyyf.com/mcp`) and optional local zero-dependency CLI (`uvx --from git+https://github.com/95xp4qk8y5-code/axivault-mcp-toolkit axivault-mcp-toolkit`).

## Recommended Workflow
1. **Free Live Sample Previews (`$0.00`, Zero API Keys)**:
   - Call `preview_x402_sample` (or `GET https://x402.0xyyf.com/v1/<slug>/sample`) to inspect live market & security snapshots before any paid execution.
2. **25 Parameterized x402 v2 Feeds (`$0.05 Base USDC` flat, Pre-Settlement Input Validation)**:
   - `metamorpho_curator_timelock_audit`: Live on-chain MetaMorpho (Morpho Blue) curated lending vault governance audit (canonical Morpho Blue singleton binding, timelock exit window, guardian veto, active `pendingGuardian`/`pendingTimelock` rotations & queue locks across 5 EVM mainnets).
   - `erc7802_crosschain_timelock_audit`: Live on-chain ERC-7802 (`0x33331994`) `crosschainMint`/`crosschainBurn` & OP Stack `SuperchainERC20` mint-authority verification plus OpenZeppelin `TimelockController` (`minDelay`, open `PROPOSER/EXECUTOR_ROLE=address(0)`) & `Governor` flash-loan voting-delay audit across 5 EVM mainnets.
   - `pectra_validator_exit_consolidation_audit`: Live Ethereum Mainnet Beacon + Execution Pectra `0x02` compounding withdrawal credentials, EIP-7002 triggerable exit fee/authority, and EIP-7251 `2048 ETH` `MaxEB` consolidation auditor.
   - `erc7683_crosschain_intent_audit`: Live on-chain ERC-7683 cross-chain intent settler (Across V3, UniswapX Priority/Dutch Reactor, CoW GPv2), Permit2 `permitWitnessTransferFrom` witness binding, ERC-7821 batch-executor `opData` drain checks & free-option decay MEV audit across 5 EVM mainnets.
   - `erc7579_smart_account_module_audit`: Live on-chain ERC-7579 modular smart account (ZeroDev Kernel v3, Rhinestone Safe7579, Biconomy Nexus) & ERC-7710/ERC-7715 session-key module type, DelegateCall mode, `executeFromExecutor` & upgrade-rug audit across 5 EVM mainnets.
   - `erc4626_vault_inflation_audit`: Live on-chain ERC-4626 tokenized vault virtual-shares decimals offset, zero-share donation inflation-attack checks, `previewDeposit->previewRedeem` round-trip exit-fee simulation in bps, and EIP-1967 proxy Safe/Timelock governance audit across 5 EVM mainnets.
   - `erc8183_escrow_counterparty_audit`: Live on-chain ERC-8183 agentic job-escrow bytecode disassembly, EIP-1967 proxy single-EOA vs Safe/Timelock upgrade-rug detection, client/evaluator self-dealing collusion checks, EIP-7702 sweeper check & USDC budget solvency across 5 EVM mainnets.
   - `cdp_stability_pool_yield`: Liquity V2 `BOLD`/`LUSD`, Resupply `reUSD`/`sreUSD`, Curve `scrvUSD`, Sky `sUSDS`, Aave `sGHO`, Frax `sfrxUSD` & Gearbox V3 stability-pool APYs and hard-redemption peg arbitrage in bps.
   - `btcfi_crypto_price_peg`: Dual-oracle USD crypto token prices (`BTC`, `ETH`, `SOL`, `BNB`, `SUI`, `LINK`, `AAVE`, `HYPE`) + Lombard `LBTC`, `cbBTC`, `WBTC`, `tBTC`, `SolvBTC`, `uniBTC` peg spreads in bps & `$7B+` BTCfi yield vaults.
   - `erc8004_agent_trust_audit`: On-chain ERC-8004 `IdentityRegistry` & `ReputationRegistry` auditor + cryptographic `x402 payTo` match across 5 EVM mainnets.
   - `dex_clmm_lp_il_yield`, `defi_lending_kink_arb`, `solana_lst_peg_arb`, `gmx_perp_funding_gm_yield`, `eip7702_delegation_audit`, `evm_audit`, `ghsa_supply_chain_audit`, `rwa_stablecoin_yield_peg`, `mev_intent_quote`, `rollup_da_blob_cost`, `restaking_lrt_risk`, `crosschain_bridge_risk`, `pendle_pt_yield`, `polymarket_yield`, `brand_check`.
