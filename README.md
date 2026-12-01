# Hey, I'm Austin Spraggins

I'm a software engineer in Fresno, California. I met Jay Raynor through a full-stack job at a gelato shop. We built LineCrush together, from the first searchable player cards to a sports research business with paying customers. I started our SwiftUI and Kotlin apps and took them through store review. I also built the fleet of coding agents and C2, the tracker Jay and I use to keep shipping them.

I'm still a co-founder and CTO, and I'm looking for my next full-time, hands-on engineering job. I like building with people I can learn from. [Why I'm stepping back from the day-to-day](https://www.spragginsdesigns.xyz/blog/2026-11-19-linecrush-doesnt-need-me-full-time-anymore) · [Résumé](https://www.spragginsdesigns.xyz/resume) · [Email me](mailto:spragginsdesigns@gmail.com)

## The fleet and C2

I'm an expert at directing AI agents. I know how to brief them properly, how to review their work, and when to stop one that's headed the wrong way. I built both from a terminal running Claude Code and Codex. I planned the architecture, wrote the skills and custom commands the agents use, and reviewed their code. One of my commands is `/prove-it`. We once shipped a database fix that passed when we ran the SQL by hand. The app's account-link handler still failed before it reached that SQL. I changed what we asked the agents to demonstrate and had the fix checked by actually linking an account.

- **An agent could resume the right conversation in the wrong checkout.** One worker hit a usage limit with a local commit it hadn't pushed. It came back 22 seconds later and could tell you all about a fix that had disappeared from disk. I'd built Codex recovery around keeping the session and working tree together. A fix through the fleet brought the same behavior to Claude. The replay runs that pause before and after the fix, with a real Git commit and a log that only exists on disk. [Run the Git replay](./engineering/linecrush-agent-fleet/replay_resume.py)
- **Two requests for the same job could turn into zero jobs.** In C2, the tracker I built to replace Linear, a request to start an issue could arrive while its dependency was still open. If the worker marked that request handled, finishing the dependency never woke the issue back up. I kept blocked requests pending and had each poll look at runnable work first, so old blocked requests couldn't fill the batch. C2 already created the job and acknowledged its requests in one database transaction, and the fix kept that true. The public example runs the old behavior first so you can watch the job go missing, then runs the fix. [Run the dependency tests](./engineering/linecrush-agent-fleet/test_dependencies.py)

I built C2 alongside the running fleet. I wrote the contract for claiming an issue first, then worked across terminal sessions on the tracker client, the storage layer and the tools the agents could call. That let me move callers over before switching the data. We kept the old issue numbers and brought 14,025 job records across at cutover. By November 17, 2026, the fleet had completed 14,111 jobs, 10,745 with a recorded commit link. For one change you can actually see on a phone, follow the first-quarter leaders feature into LineCrush for iOS 2.9.0. [Release walkthrough](./engineering/linecrush-agent-fleet) · [App Store](https://apps.apple.com/us/app/linecrush-sports-research/id6774968606) · [Google Play](https://play.google.com/store/apps/details?id=com.linecrush.android)

## Shipped

**LineCrush** is where Jay and I learned to do this together. One of my backend projects started as a paper-trading engine and grew into live execution across multiple venues. A partial fill already changes your position. And if a reply goes missing, sending the same order again can buy it twice. I built reconciliation and duplicate-order protection for those cases. Jay brought the trading expertise. [LineCrush](https://www.linecrush.com) · [Trading case study](https://www.spragginsdesigns.xyz/work/linecrush#trading-infrastructure)

**SureWord** is the Bible study app I built for web, Android, iPhone, iPad and Mac. One billing bug I fixed could leave a paying reader on Free after Apple reversed a refund. Restoring Pro on every reversal would have introduced the opposite bug. What if last month's reversal showed up *after this month's refund*? The fix checks which purchase Apple is talking about. These are the two cases in my public replay. [Reducer and tests](./engineering/sureword-membership) · [SureWord](https://sureword.app)

```js
assert.deepEqual(replay(renewal, refund, reversal), reversal);
assert.deepEqual(replay(refund, { ...reversal, period: 1 }), refund);
```

**Gunmetal Orbit** is my space mining game. I built it in Godot and got it onto Steam in 67 days. Then I shipped a build whose executable returned a good exit code even though the game logged 27 script errors at startup. A mod plugin had rewritten the scripts during export. I disabled it and shipped the hotfix that day. The release check now plays the exported game all the way through launching, mining ore, fighting and banking the cargo. I want to know a player can get back to the station with something to sell. [Steam](https://store.steampowered.com/app/4975430) · [Release history](https://games.linecrush.com/gunmetal-orbit/changelog)

## Code you can dig into

- **tty7, Rust.** If you typed `exit` in SSH, you could get a stray `^U` at your local prompt. The terminal remembered the line you'd *already submitted* and sent a cleanup keystroke to the shell that took over. I fixed where that record ends while preserving anything you type after Enter. You can read the merged diff and the tests that inspect what the terminal sends. [Merged patch](https://github.com/l0ng-ai/tty7/pull/877/files) · [All my tty7 contributions](https://github.com/l0ng-ai/tty7/pulls?q=is%3Apr+author%3Aspragginsdesigns)
- **FileSteward AI, Android.** You approve two renames. Another app edits the second file just after the first rename succeeds. FileSteward has to tell you exactly which change it made and which file now needs your review. There's a small reproduction that changes the file between writes. [Run the four cases](./engineering/filesteward-file-review)
- **SaveALife CPR, Python.** After the Red Cross changed its registration portal, I rebuilt the integration that gets a Bookeo customer onto the instructor's roster. A course name and a date look like a match until two locations teach the same class on the same Saturday. [Follow one booking](./engineering/savealife-registration)

[More of my work](https://www.spragginsdesigns.xyz) · [LinkedIn](https://www.linkedin.com/in/spragginsdesigns/) · [Games on itch.io](https://spragginsdesigns.itch.io/)
