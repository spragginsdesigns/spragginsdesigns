[![Austin Spraggins, Co-Founder & CTO at LineCrush, Senior Software Engineer](./sierra.jpg)](https://www.spragginsdesigns.xyz/)

# Hey, I'm Austin Spraggins

I'm a software engineer in Fresno, California. I met Jay Raynor through a full-stack job at a gelato shop. We built LineCrush together, from the first searchable player cards to a sports research business with paying customers. I started our SwiftUI and Kotlin apps and took them through store review. I also built the fleet of coding agents and C2, the tracker Jay and I use to keep shipping them, making the codebase semi-autonomous, and almost entirely autonomous, aside from human reviews and human-only decisions. 

I'm still a co-founder and CTO, and I'm looking for my next full-time, hands-on engineering job. I am no longer working day-to-day with LineCrush and I have little interest in making a new startup. I want to work with a company I really like and respect and will be where I can work there the rest of my life. I like building with people I can learn from and are on the cutting edge of everything and learn new things everyday. [Why I'm stepping back from the day-to-day](https://www.spragginsdesigns.xyz/blog/2026-11-19-linecrush-doesnt-need-me-full-time-anymore) · [Résumé](https://www.spragginsdesigns.xyz/resume) · [Email me](mailto:spragginsdesigns@gmail.com)

## The fleet and C2

I built the 24/7 Claude Code and Codex fleet that Jay and I use to ship LineCrush. I also built C2, the tracker that replaced Linear. We had roughly 19,000 issues to move, and the agents were still picking up work. I moved the workers first. I gave them one way to claim an issue and report what they shipped. At first, those calls still went to Linear. Once the workers used that interface, I could switch it over to C2. Jay and I kept our issue numbers, and 14,025 existing job records came across with them. [Engineering case study](https://www.spragginsdesigns.xyz/work/linecrush#c2)

In a week we measured in July 2026, the fleet averaged 7.1 jobs running at once and reached 30. By November, 2,853 fleet-authored commits reached our production branch in one month, about 95 a day excluding merges. The agents wrote and tested those patches. I designed the workflow and the checks they have to pass. Jay and I oversee releases together.

One of those checks came from a Discord account-linking bug. An agent ran the SQL against test rows and showed that it merged the accounts correctly. A customer clicking **Connect Discord** still got “Failed to connect Discord account.” The callback tried to give their main account a Discord ID that their old profile still held. PostgreSQL rejected the duplicate before the merge query could run. We changed the order so the old profile was merged before the main account claimed the ID, all in one transaction. I changed what counted as proof: complete the Discord linking flow in Chrome and check the resulting account.

We shipped eight iOS versions in November. On November 9, a subscriber asked for first-quarter NFL stats. We already had the data, but customers could only select the fourth quarter. The fleet carried the change through the API and the web, iOS and Android clients. We sent the subscriber a link to the new board. Two days later, first-quarter leaders were in the iOS 2.9.0 release notes. That's a release I can point to when someone asks what the fleet actually ships. [App Store version history](https://apps.apple.com/us/app/linecrush-sports-research/id6774968606)

[Follow the release](./engineering/linecrush-agent-fleet) · [Replay an interrupted worker](./engineering/linecrush-agent-fleet/replay_resume.py) · [Run the dependency tests](./engineering/linecrush-agent-fleet/test_dependencies.py)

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
- **Tab Sweep, Chrome extension.** Claude and Codex kept leaving saved tab groups in my bookmarks bar, and closing the tabs didn't remove them. Chrome's extension API can't see a saved group once its window is closed. So Tab Sweep comes with a small Mac and Windows helper that reads the list from Chrome's own menu, and you can clear the whole thing in one go. It's free and MIT licensed. [Add to Chrome](https://chromewebstore.google.com/detail/tab-sweep/akmhckjnngnifamllnccppgceofgamlk) · [Source](https://github.com/spragginsdesigns/tab-sweep)
- **FileSteward AI, Android.** You approve two renames. Another app edits the second file just after the first rename succeeds. FileSteward has to tell you exactly which change it made and which file now needs your review. There's a small reproduction that changes the file between writes. [Run the four cases](./engineering/filesteward-file-review)
- **SaveALife CPR, Python.** After the Red Cross changed its registration portal, I rebuilt the integration that gets a Bookeo customer onto the instructor's roster. A course name and a date look like a match until two locations teach the same class on the same Saturday. [Follow one booking](./engineering/savealife-registration)

[More of my work](https://www.spragginsdesigns.xyz) · [LinkedIn](https://www.linkedin.com/in/spragginsdesigns/) · [Games on itch.io](https://spragginsdesigns.itch.io/)
