import { applySnapshot } from './membership.mjs';

const events = [
  ['Current period renewed', { period: 2, revision: 1, plan: 'Pro' }],
  ['Current purchase refunded', { period: 2, revision: 2, plan: 'Free' }],
  ['Refund reversed', { period: 2, revision: 3, plan: 'Pro' }],
  ['Previous period refund delivered late', { period: 1, revision: 8, plan: 'Free' }],
];

let membership;
for (const [description, snapshot] of events) {
  membership = applySnapshot(membership, snapshot);
  console.log(description.padEnd(40), membership.plan);
}
