# SureWord | When Apple reverses a refund

A reader paid for Pro, got a refund, then had the refund reversed. SureWord could leave them on Free until the next renewal. I fixed that across the Apple billing path. An update for the current purchase needed to restore access immediately. An old purchase showing up late also had to leave the current membership alone. [SureWord case study](https://www.spragginsdesigns.xyz/work/sureword) · [iPhone, iPad and Mac app](https://apps.apple.com/app/id6820260211)

## Replay the failure

From this directory, run the example with Node 20 or newer. It uses synthetic billing events and has no dependencies.

```sh
node demo.mjs
node --test membership.test.mjs
```

| Event received | What the reader should see |
| --- | --- |
| The store confirms a new paid period | Pro |
| The store refunds that purchase | Free |
| The store reverses the refund for that purchase | Pro again |
| A delayed refund arrives for last month's purchase | Still Pro |

A tempting fix is to give the reader Pro whenever a refund reversal arrives. That breaks in the other direction when last month's reversal arrives after this month's refund. The tests replay both directions. There's also a test that delivers the same event twice.

## What the example models

The small reducer below the replay works on one subscription. It compares a billing period and a revision within that period before accepting a new snapshot. The numbered periods and revisions are part of the example's input. They make the ordering rule visible in a few lines of code. [Reducer](./membership.mjs) · [Tests](./membership.test.mjs)

In SureWord I also had to decide which source could change the membership. A device presenting an old purchase must never undo a store-confirmed refund. The real product handles verified store events, renewal, expiration and grace periods, and presents a shared membership across Apple, Google Play and Stripe. This standalone example starts after verification and focuses on refund ordering.
