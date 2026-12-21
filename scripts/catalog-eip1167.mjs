import assert from 'node:assert/strict';
import { keccak256 } from 'ethers';

// The canonical EIP-1167 runtime is exactly 45 bytes, including the PUSH20 operand.
export function eip1167Target(code) {
  if (typeof code !== 'string' || code.length !== 92) return null;
  const match = /^0x363d3d373d3d3d363d73([0-9a-f]{40})5af43d82803e903d91602b57fd5bf3$/i.exec(code);
  return match ? `0x${match[1].toLowerCase()}` : null;
}

// These clone templates append immutable arguments to delegated calldata.
export function cloneWithImmutableArgumentsTarget(code) {
  if (typeof code !== 'string') return null;
  const variants = [
    /^0x363d3d3761([0-9a-f]{4})603836393d3d3d3661\1(?:013d73)([0-9a-f]{40})5af43d82803e903d91603657fd5bf3([0-9a-f]+)$/i,
    /^0x3d3d3d3d363d3d3761([0-9a-f]{4})603736393661\1(?:013d73)([0-9a-f]{40})5af43d3d93803e603557fd5bf3([0-9a-f]+)$/i,
  ];
  for (const pattern of variants) {
    const match = pattern.exec(code);
    if (!match) continue;
    const [, length, target, data] = match;
    const copiedBytes = Number.parseInt(length, 16);
    if (data.length !== copiedBytes * 2 || copiedBytes < 2) return null;
    const immutableArgumentBytes = copiedBytes - 2;
    if (Number.parseInt(data.slice(-4), 16) !== immutableArgumentBytes) return null;
    return { address: '0x' + target.toLowerCase(), immutableArgumentBytes };
  }
  return null;
}

export function eip1167Reads(sets, protocol, block) {
  const reads = new Map();
  for (const set of sets.filter((s) => s.file.startsWith(`pinned-state-${protocol}-`))) {
    const requestIds = new Set();
    for (const [i, label] of set.labels.entries()) {
      if (label.kind !== 'eip1167-runtime' || label.protocol !== protocol) continue;
      const { address } = label;
      assert.match(address, /^0x[0-9a-f]{40}$/);
      assert.ok(!reads.has(address), `${address}: duplicate EIP-1167 capture`);
      assert.ok(set.endpoint && set.crossCheckEndpoint && set.endpoint !== set.crossCheckEndpoint, `${address}: EIP-1167 runtime needs two distinct providers`);
      const request = set.request?.[i];
      assert.equal(request?.method, 'eth_getCode', `${address}: EIP-1167 capture method`);
      assert.ok(!requestIds.has(request.id), `${address}: duplicate EIP-1167 request ID`);
      requestIds.add(request.id);
      assert.deepEqual(request.params, [address, block], `${address}: EIP-1167 capture address or block`);
      assert.equal(label.stored, undefined, `${address}: EIP-1167 requires raw runtime bytes`);
      const code = set.rpc.get(request.id)?.result;
      assert.equal(set.cross?.get(request.id)?.result, code, `${address}: EIP-1167 runtime differs between providers`);
      const target = eip1167Target(code);
      assert.ok(target, `${address}: invalid canonical EIP-1167 runtime`);
      const runtimeHash = keccak256(code);
      reads.set(address, { target, runtimeHash, reads: [set.endpoint, set.crossCheckEndpoint].map((endpoint) => ({ endpoint, runtimeHash })) });
    }
  }
  return reads;
}

export function eip1167Callable(fn, address) {
  return { ...fn, id: `${address}:${fn.selector ?? fn.signature.slice(0, -2)}`, contractId: address };
}
