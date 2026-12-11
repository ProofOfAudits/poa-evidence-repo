// EVM chains the function catalog covers, shared by the catalog pipeline (veersec frontend/scripts) and the evidence
// verifier (poa-evidence-repo scripts). Keep both copies byte-identical.
// A protocol config names its chain with `chainId`; an Ethereum config omits it. Ethereum's pinned block is the base
// capture's (catalog/pinned-state.json and manifest.json), so it is not repeated here. Every other chain records its
// pinned block { number (hex), hash } once, from a two-provider `capture-catalog-state.mjs --pin-latest` run.
export const ETHEREUM_CHAIN_ID = 1;

export const CHAINS = {
  1: { chainId: 1, name: 'Ethereum', rpc: { primary: 'https://ethereum.drpc.org', crossCheck: 'https://rpc.mevblocker.io' } },
  // Neither provider is an archive node (about 2,000 and 100 blocks of state): the pinned state cannot be re-read later.
  4663: { chainId: 4663, name: 'Robinhood Chain', rpc: { primary: 'https://rpc.mainnet.chain.robinhood.com', crossCheck: 'https://robinhood-rpc.publicnode.com' }, block: { number: '0x81269a1', hash: '0x7a8f37280c700a68489e6272ac06ee8190af6899f06731c06f8c82dba5dec658' } },
};

/** The chain of a protocol config (Ethereum when chainId is omitted); throws for an unregistered chain id. */
export function chainOf(config) {
  const chain = CHAINS[config.chainId ?? ETHEREUM_CHAIN_ID];
  if (!chain) throw Error(`${config.id ?? 'config'}: chainId ${config.chainId} is not registered in catalog-chains.mjs`);
  return chain;
}
