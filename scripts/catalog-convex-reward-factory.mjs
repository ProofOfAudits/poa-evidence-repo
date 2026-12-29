import assert from 'node:assert/strict';
import {getCreateAddress} from 'ethers';

// Reconcile the RewardFactory's whole CREATE sequence and its known Booster parents.
export function verifyConvexRewardFactoryInventory(inventory, booster, contracts, block, blockHash) {
  assert.equal(inventory.schemaVersion, 'poa-convex-reward-factory-inventory-v1');
  assert.equal(inventory.block, block);
  assert.equal(inventory.blockHash, blockHash);

  const factory = contracts.get('convex-reward-factory');
  const reward = contracts.get('convex-virtual-balance-reward-pool');
  const parentTemplate = contracts.get('convex-pool-rewards');
  assert.equal(inventory.factory, factory.address);
  assert.equal(inventory.nonceRequest.method, 'eth_getTransactionCount');
  assert.deepEqual(inventory.nonceRequest.params, [factory.address, block]);
  const responses = Object.entries(inventory.nonceResponses);
  assert.equal(responses.length, 2);
  const [first, second] = responses.map(([, value]) => value);
  assert.equal(first.id, inventory.nonceRequest.id);
  assert.deepEqual(first, second);
  const nonce = Number(BigInt(first.result));
  assert.ok(Number.isSafeInteger(nonce) && nonce > 1);

  const snapshots = Object.values(booster.captures);
  assert.equal(snapshots.length, 2);
  assert.deepEqual(snapshots[0].pools, snapshots[1].pools);
  const parentPoolAddresses = new Set(snapshots[0].pools.map(row => row.rewards.toLowerCase()));
  const rewardAddresses = new Set([reward.address, ...reward.sameCode.members.map(member => member.address)]);
  assert.equal(rewardAddresses.size, reward.sameCode.count);
  assert.equal(inventory.children.length, nonce - 1);
  const accountedRewards = new Set();
  const accountedParents = new Set();

  for (const [position, row] of inventory.children.entries()) {
    const expectedNonce = position + 1;
    assert.equal(row.nonce, expectedNonce);
    assert.equal(row.address, getCreateAddress({from: factory.address, nonce: expectedNonce}).toLowerCase());
    if (row.runtimeHash === reward.runtimeHash) {
      accountedRewards.add(row.address);
    } else {
      assert.equal(row.runtimeHash, parentTemplate.runtimeHash, row.address + ': unexpected RewardFactory child runtime hash');
      assert.ok(parentPoolAddresses.has(row.address), `${row.address}: unexpected RewardFactory child runtime`);
      accountedParents.add(row.address);
    }
  }
  assert.deepEqual(accountedParents, parentPoolAddresses);
  assert.deepEqual(accountedRewards, rewardAddresses);
}
