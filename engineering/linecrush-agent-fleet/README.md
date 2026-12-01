# LineCrush | Following an agent's work into a release

I built the coding-agent fleet that Jay and I use to maintain LineCrush. Once several agents were working at the same time, the question I wanted to answer from my phone was simple. If an agent said it fixed something, could I see what changed and whether a customer could actually use it?

## One feature you can check

Look up version **2.9.0** in the iOS app's version history. The release added first-quarter passing, rushing and receiving leaders to Signals. Our public case study shows how we tracked that work. The version history gives you a second place to check where it landed. [Engineering case study](https://www.spragginsdesigns.xyz/work/linecrush#c2) · [LineCrush on the App Store](https://apps.apple.com/us/app/linecrush-sports-research/id6774968606)

| Question | What I look for |
| --- | --- |
| What was the agent asked to change? | The issue and the behavior someone should be able to reproduce. |
| What actually changed? | The run and its linked commit, so I can review the diff. |
| Did the change work? | A check of the affected feature in the running product. |
| Which version reached users? | The release record for the client that shipped the change. |

## Why I replaced Linear

I wanted the issue, the run and the evidence in the same place. Moving everything at once would have made the tracker migration a dependency for every job already running. I put an interface in front of the workers first, then imported and checked roughly 19,000 historical issues while the fleet kept shipping.

On November 17, 2026, the fleet had completed 14,111 jobs. Of those, 10,745 had a recorded commit link. A completed job, a linked commit and a released feature answer three different questions. That's why I kept them separate in C2. [Fleet snapshot and published work](https://github.com/spragginsdesigns#shipped) · [How the fleet changed my day-to-day work](https://www.spragginsdesigns.xyz/blog/2026-11-19-linecrush-doesnt-need-me-full-time-anymore)
