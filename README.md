[![Austin Spraggins, Co-Founder & CTO at LineCrush, Senior Software Engineer](./sierra.jpg)](https://www.spragginsdesigns.xyz/)

# Hey, I'm Austin Spraggins

I'm a software engineer in Fresno, California. I met Jay Raynor through a full-stack job at a gelato shop, and we built LineCrush together, from the first searchable player cards to a sports research business with paying customers. I started our SwiftUI and Kotlin apps and took them through store review. I also built the fleet of coding agents we ship with, and C2, the tracker Jay and I use to run it.

I'm still a co-founder, but LineCrush doesn't need me day to day anymore, so I'm looking for my next full-time, hands-on engineering job. I have little interest in making a new startup. I want to work at a company I really like and respect, somewhere I could stay the rest of my life, with people I can learn from who are on the cutting edge. [Why I'm stepping back from the day-to-day](https://www.spragginsdesigns.xyz/blog/2026-11-19-linecrush-doesnt-need-me-full-time-anymore) · [Résumé](https://www.spragginsdesigns.xyz/resume) · [Email me](mailto:spragginsdesigns@gmail.com)

## The fleet and C2

I built the 24/7 Claude Code and Codex fleet that Jay and I use to ship LineCrush. The agents write and test the patches. I designed the workflow and the checks they have to pass, and Jay and I oversee releases together. By November, 2,853 fleet-authored commits reached our production branch in one month, about 95 a day excluding merges.

I also built C2, the tracker that replaced Linear. We had roughly 19,000 issues to move and the agents were still picking up work, so I moved the workers first. I gave them one way to claim an issue and report what they shipped, then switched that over to C2. We kept our issue numbers. [Engineering case study](https://www.spragginsdesigns.xyz/work/linecrush#c2)

Here's one release I can point to. On November 9, a subscriber asked for first-quarter NFL stats. The fleet carried the change through the API and the web, iOS and Android clients, and two days later it was in the iOS 2.9.0 release notes. [App Store version history](https://apps.apple.com/us/app/linecrush-sports-research/id6774968606)

[Follow the release](./engineering/linecrush-agent-fleet) · [Replay an interrupted worker](./engineering/linecrush-agent-fleet/replay_resume.py) · [Run the dependency tests](./engineering/linecrush-agent-fleet/test_dependencies.py)

## Other things I've shipped

- [LineCrush](https://www.linecrush.com) trading backend. It started as a paper-trading engine and grew into live execution across multiple venues, with reconciliation for partial fills and duplicate-order protection. Jay brought the trading expertise. [Trading case study](https://www.spragginsdesigns.xyz/work/linecrush#trading-infrastructure)
- [SureWord](https://sureword.app), the Bible study app I built for web, Android, iPhone, iPad and Mac. One billing bug I fixed could leave a paying reader on Free after Apple reversed a refund. [Reducer and tests](./engineering/sureword-membership)
- [Gunmetal Orbit](https://store.steampowered.com/app/4975430), my space mining game. I built it in Godot and got it onto Steam in 67 days. [Release history](https://games.linecrush.com/gunmetal-orbit/changelog)
- [Tab Sweep](https://chromewebstore.google.com/detail/tab-sweep/akmhckjnngnifamllnccppgceofgamlk), a free Chrome extension that clears out the saved tab groups Claude and Codex kept leaving in my bookmarks bar. [Source](https://github.com/spragginsdesigns/tab-sweep)
- tty7, a Rust terminal for coding agents. If you typed `exit` in SSH, you could get a stray `^U` at your local prompt, and I fixed it. [Merged patch](https://github.com/l0ng-ai/tty7/pull/877/files) · [All my tty7 contributions](https://github.com/l0ng-ai/tty7/pulls?q=is%3Apr+author%3Aspragginsdesigns)
- FileSteward AI, Android. If another app edits a file between two renames you approved, it tells you exactly which change it made and which file needs your review. [Run the four cases](./engineering/filesteward-file-review)
- SaveALife CPR, Python. After the Red Cross changed its registration portal, I rebuilt the integration that gets a Bookeo customer onto the instructor's roster. [Follow one booking](./engineering/savealife-registration)

If you want any more, just ask. [More of my work](https://www.spragginsdesigns.xyz) · [LinkedIn](https://www.linkedin.com/in/spragginsdesigns/) · [Games on itch.io](https://spragginsdesigns.itch.io/)
