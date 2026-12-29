import assert from 'node:assert/strict';
import { Interface } from 'ethers';

const multicall = '0xca11bde05977b3631167028862be2a173976ca11';
const crv = '0xd533a949740bb3306d119cc777fa900ba034cd52cd';
const zero = '0x' + '0'.repeat(40);
const aggregator = new Interface([
  'function aggregate3((address target, bool allowFailure, bytes callData)[] calls) view returns ((bool success, bytes returnData)[] returnData)',
]);
const stashAbi = new Interface([
  'function tokenCount() view returns (uint256)',
  'function tokenWrapperImplementation() view returns (address)',
  'function tokenList(uint256) view returns (address)',
  'function tokenInfo(address) view returns (address token, address rewardAddress, address wrapperAddress)',
]);
const wrapperAbi = new Interface([
  'function token() view returns (address)',
  'function rewardPool() view returns (address)',
]);

export function verifyConvexStashWrappers(census, contracts, block, blockHash) {
  assert.equal(census.schemaVersion, 'poa-convex-stash-wrapper-census-v1');
  assert.equal(census.multicall, multicall);
  assert.equal(census.block, block);
  assert.equal(census.blockHash, blockHash);
  const wrapper = contracts.get('convex-stash-token-wrapper');
  assert.equal(census.wrapperImplementation, wrapper.address);
  const classes = ['convex-extra-reward-stash-v3', 'convex-stash-v3-wrapper-build'];
  assert.deepEqual(census.stashClassIds, classes);
  const stashes = classes.flatMap(id => contracts.get(id).eip1167Instances.members.map(member => member.address));
  assert.equal(new Set(stashes).size, stashes.length);

  const captures = Object.values(census.captures);
  assert.equal(captures.length, 2, 'Wrapper census needs two providers');
  assert.equal(Object.keys(census.captures).some(endpoint => !endpoint.startsWith('https://')), false);
  const [primary, cross] = captures;
  assert.deepEqual(primary, cross, 'Wrapper census differs by provider');
  const [chain, header] = primary.pin;
  assert.deepEqual(chain.request.params, []);
  assert.equal(chain.request.method, 'eth_chainId');
  assert.equal(chain.request.id, chain.response.id);
  assert.equal(chain.response.result, '0x1');
  assert.deepEqual(header.request.params, [block, false]);
  assert.equal(header.request.method, 'eth_getBlockByNumber');
  assert.equal(header.request.id, header.response.id);
  assert.equal(header.response.result.hash, blockHash);
  assert.equal(header.response.result.number, block);

  const calls = primary.evidence.flatMap(({ request, response }, index) => {
    assert.equal(request.method, 'eth_call');
    assert.equal(request.id, index + 2);
    assert.equal(response.id, request.id);
    const [{ to, data }, atBlock] = request.params;
    assert.equal(to, multicall);
    assert.equal(atBlock, block);
    const [requests] = aggregator.decodeFunctionData('aggregate3', data);
    const [responses] = aggregator.decodeFunctionResult('aggregate3', response.result);
    assert.equal(requests.length, responses.length);
    return requests.map(([address, , calldata], i) => {
      const [success, returndata] = responses[i];
      assert.equal(success, true);
      return { address: address.toLowerCase(), calldata, returndata };
    });
  });
  let cursor = 0;
  const read = (address, abi, fn, args = []) => {
    const entry = calls[cursor++];
    assert.equal(entry?.address, address, `${fn} target`);
    assert.equal(entry.calldata, abi.encodeFunctionData(fn, args), `${fn} calldata at ${address}`);
    return [...abi.decodeFunctionResult(fn, entry.returndata)].map(x => typeof x === 'string' ? x.toLowerCase() : x);
  };
  const counts = stashes.map(address => Number(read(address, stashAbi, 'tokenCount')[0]));
  const market = stashes.map((address, i) => {
    const [wrapperTarget] = read(address, stashAbi, 'tokenWrapperImplementation');
    assert.equal(wrapperTarget, wrapper.address);
    return { address, count: counts[i], wrapperTarget };
  });
  assert.deepEqual(market, primary.market);
  assert.equal(counts.reduce((sum, count) => sum + count, 0), primary.rows.length);
  const keys = market.flatMap(({ address: stash, count }) =>
    Array.from({ length: count }, (_, index) => ({ stash, index, token: read(stash, stashAbi, 'tokenList', [index])[0] })));
  const rows = keys.map(key => {
    const [token, rewardAddress, wrapperAddress] = read(key.stash, stashAbi, 'tokenInfo', [key.token]);
    assert.equal(token, key.token);
    assert.equal(wrapperAddress === zero, token === crv);
    assert.equal(rewardAddress === zero, token === crv);
    return { ...key, rewardAddress, wrapperAddress };
  });
  assert.deepEqual(rows, primary.rows);
  const wrappers = rows.filter(row => row.wrapperAddress !== zero);
  for (const { wrapperAddress, token, rewardAddress } of wrappers) {
    assert.equal(read(wrapperAddress, wrapperAbi, 'token')[0], token);
    assert.equal(read(wrapperAddress, wrapperAbi, 'rewardPool')[0], rewardAddress);
  }
  assert.equal(cursor, calls.length, 'Unexpected extraneous wrapper reads');
  const membership = wrapper.eip1167Instances.members.map(member => member.address).sort();
  assert.deepEqual(membership, wrappers.map(row => row.wrapperAddress).sort(), 'Wrapper membership is incomplete');
}
