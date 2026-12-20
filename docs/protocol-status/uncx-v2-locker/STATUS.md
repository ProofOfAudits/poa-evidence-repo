# UNCX legacy V2 lockers on Ethereum

UNCX’s legacy V2 registry lists the Uniswap locker at `0x663a5c229c09b049e36dcc11a9b0d4a8eb9db214` and the SushiSwap locker at `0xed9180976c2a4742c7a57354fd39d8bec6cbd8ab`. Each deployed runtime has an exact Sourcify source match. Two Ethereum providers reproduced the runtime and proxy-slot reads at block 26,392,435. Each deployment contributes 29 callable rows.

[Official legacy Ethereum deployment registry](https://docs.uncx.network/archives/liquidity-lockers-v2-legacy-app/) · [Pinned Ethereum evidence](../../../data/catalog/pinned-state-uncx-v2-locker-2026-12-20.json)

## Audit scope

Chainsulting scopes UniswapV2Locker.sol and its direct imports on page 13 and explicitly approves the legacy Ethereum Uniswap locker address on page 22. Page 9 provides a source fingerprint that differs from the preserved deployed file. The precise reviewed file bytes were unavailable. Page 8 lists Ownable as an imported dependency. The 29 callable rows at this address have **Audit found, code not confirmed**.

The 29 rows at the separately listed SushiSwap locker have **No report found yet** for their deployed scope. The 2020 report lists the Uniswap locker address. The 2021 follow-up describes a Uniswap LP locker and gives a different fingerprint from either deployed locker. Its scope does not establish a SushiSwap deployment attribution.

[Chainsulting 2020 audit](https://raw.githubusercontent.com/softstackHQ/Smart-Contract-Security-Audits/b828cf4a23b1bd57c9e65ad8fb7587c37d5e0709/Unicrypt/02_Smart%20Contract%20Audit%20Unicrypt_Locking_V2.pdf) · [Audit scope search](../../../data/supplements/full-version-uncx-v2-locker-audit-search.v1.json)
