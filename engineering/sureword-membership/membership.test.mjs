import test from 'node:test';
import assert from 'node:assert/strict';
import { applySnapshot } from './membership.mjs';

const renewal = { period: 2, revision: 1, plan: 'Pro' };
const refund = { period: 2, revision: 2, plan: 'Free' };
const reversal = { period: 2, revision: 3, plan: 'Pro' };
const replay = (...events) => events.reduce(applySnapshot, null);

test('a reversal restores Pro after a refund in the same period', () => {
  assert.deepEqual(replay(renewal, refund), refund);
  assert.deepEqual(replay(renewal, refund, reversal), reversal);
});

test('a delayed refund leaves the restored membership alone', () => {
  assert.deepEqual(replay(reversal, { ...refund, period: 1, revision: 8 }), reversal);
  assert.deepEqual(replay(reversal, refund), reversal);
});

test('a reversal from an older period cannot restore a refunded membership', () => {
  assert.deepEqual(replay(refund, { ...reversal, period: 1 }), refund);
});

test('a duplicate leaves the existing snapshot intact', () => {
  const state = replay(refund, reversal);
  assert.equal(applySnapshot(state, { ...reversal }), state);
});

test('a renewal in a newer period can restart revision counting', () => {
  const nextPeriod = { ...renewal, period: 3 };
  assert.deepEqual(replay(refund, nextPeriod), nextPeriod);
});
