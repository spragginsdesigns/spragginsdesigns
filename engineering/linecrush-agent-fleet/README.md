# LineCrush | Following an agent's work into a release

I built the coding-agent fleet that Jay and I used to maintain LineCrush. Once several agents were working at the same time, the question I wanted to answer from my phone was simple. If an agent said it fixed something, could I see what changed and whether a customer could actually use it?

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

From June 23 through December 19, 2026, the fleet completed 15,348 of 16,712 jobs. Of those completed jobs, 10,970 finished on the first attempt and 11,791 had a recorded commit link. A completed job, a linked commit and a released feature answer three different questions. That's why I kept them separate in C2. [December fleet snapshot](https://github.com/spragginsdesigns/spraggins-portfolio/blob/b0c087f474281965aadc099cb4868fc12932e9cf/src/data/engineering-record.json#L2426-L2436) · [How the fleet changed my day-to-day work](https://www.spragginsdesigns.xyz/blog/2026-11-19-linecrush-doesnt-need-me-full-time-anymore)

## Two failures you can replay

From this directory, run these with Python 3 and Git. Both fit on a laptop. Each one runs the failure the way it happened first, then the fix, so you can see the difference.

```sh
python3 replay_resume.py
python3 test_dependencies.py
```

The [Git replay](./replay_resume.py) makes a local commit and leaves an uncommitted test log in the worker's checkout, then pauses the job. Before the fix, cleanup deleted that checkout and the resumed worker got a fresh checkout, with neither piece of work. After the fix, the requeue keeps the session and its checkout together. In September a Claude worker came back 22 seconds after a usage pause and hit exactly this.

The [dependency tests](./test_dependencies.py) model the queue in memory with SQLite. Two requests arrive for a blocked issue and its blocker finishes without sending another. The old behavior marked those requests handled and never started the job. The fix starts exactly one. The next pair puts 55 blocked issues ahead of one ready issue with a poll that looks at 50. Oldest first, the ready issue never comes up. Runnable work first, it starts right away. The last test interrupts the transaction after the job insert and checks that a retry still works. C2 already wrote those two things together, and both fixes kept that true. Our production fix was tested against PostgreSQL. This smaller model only handles requests to start work and has no model provider or network dependency.
