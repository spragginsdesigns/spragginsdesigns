[![Austin Spraggins · Senior Software Engineer](./assets/sierra.svg)](https://www.spragginsdesigns.xyz/)

# Austin Spraggins

**Senior Software Engineer | Full-Stack & Applied AI | TypeScript, Python, React, PostgreSQL | Co-Founder at LineCrush**

I build, run and debug production software in TypeScript, Python, React and PostgreSQL. I joined LineCrush as Senior Software Engineer, became CTO and stayed hands-on across web, native mobile, real-time data and billing. I also built the coding-agent platform we used to ship it, including crash recovery and release checks.

**I'm looking for a full-time engineering job on a team, remote in the US or local to Fresno, California.**

[Résumé](https://www.spragginsdesigns.xyz/resume) · [Portfolio](https://www.spragginsdesigns.xyz/work) · [LinkedIn](https://www.linkedin.com/in/spragginsdesigns/) · [Email](mailto:spragginsdesigns@gmail.com)

## Start here

- **[Why one search took 1.6 seconds](./engineering/slow-search/README.md)**. The query plan showed a join rescanning the players table for every result. I got that search down to about 0.7 seconds and wrote a small version you can run.
- **[An update check that kept failing](https://github.com/l0ng-ai/tty7/pull/1371)**. My pull request to tty7, a Rust terminal. Everything on my network was sharing GitHub's limit of 60 requests an hour, so I signed the check in with the user's own token and kept that token on GitHub's API.
- **[The LineCrush case study](https://www.spragginsdesigns.xyz/work/linecrush)**. The platform, the native apps, the agent fleet and a few production problems, with what I changed.

## Products I've shipped

<a href="https://www.spragginsdesigns.xyz/work/linecrush"><img align="right" width="29%" src="./assets/linecrush.webp" alt="A floodlit stadium at dusk"></a>

### <img src="./assets/icons/linecrush.webp" width="29" height="29" align="absmiddle" alt="">&nbsp;[LineCrush](https://www.linecrush.com/)

A paid sports research platform I co-founded with Jay Raynor. I started the Next.js and Python codebase, then started the SwiftUI and Kotlin apps. I also built C2, the issue tracker that replaced Linear for us.

[Web](https://www.linecrush.com/) · [App Store](https://apps.apple.com/us/app/linecrush-sports-research/id6774968606) · [Google Play](https://play.google.com/store/apps/details?id=com.linecrush.android)

<br clear="all">

<a href="https://www.spragginsdesigns.xyz/work/sureword"><img align="right" width="29%" src="./assets/sureword.webp" alt="Sunlight falling across an open Bible"></a>

### <img src="./assets/icons/sureword.webp" width="29" height="29" align="absmiddle" alt="">&nbsp;[SureWord](https://sureword.app/)

An AI Bible study app I built on my own. The model writes the explanation and the server inserts the stored verse text, so the quote comes from the Bible text itself. One membership works across Stripe, Apple and Google Play.

[Web](https://sureword.app/) · [App Store](https://apps.apple.com/app/id6820260211) · [Google Play](https://play.google.com/store/apps/details?id=com.spragginsdesigns.sureword)

<br clear="all">

<a href="https://www.spragginsdesigns.xyz/work/game-development"><img align="right" width="29%" src="./assets/games.webp" alt="A mining ship among the asteroids"></a>

### <img src="./assets/icons/gunmetal-orbit.webp" width="29" height="29" align="absmiddle" alt="">&nbsp;[Gunmetal Orbit](https://store.steampowered.com/app/4975430)

A space combat and mining game I built in Godot. It went from first playable build to a paid Steam release in 67 days, then to iPhone and iPad with touch controls.

[Steam](https://store.steampowered.com/app/4975430) · [App Store](https://apps.apple.com/app/id6835639113)

<br clear="all">

## Engineering walkthroughs

Each one covers a problem from work I shipped. The source for those products is private, so the code here is a small model written for the walkthrough, with made-up data.

| Walkthrough | The problem | Run it |
| --- | --- | --- |
| [Slow search](./engineering/slow-search/README.md) | A join rescanned a whole table for every result and sometimes linked the wrong player. | Python |
| [Reversed refunds](./engineering/sureword-membership/README.md) | Apple reversed a refund and the customer stayed on the free plan. | Node.js |
| [Interrupted agent work](./engineering/linecrush-agent-fleet/README.md) | A paused coding agent came back without its commit, and blocked jobs never started. | Python and Git |
| [Files that change after review](./engineering/filesteward-file-review/README.md) | You approve a rename, then another app edits the file. | Python |
| [Bookings to course rosters](./engineering/savealife-registration/README.md) | A client's registration portal changed how it signed in and took registrations. | Write-up only |

## Open source

- <img src="./assets/icons/tty7.svg" width="18" height="18" align="absmiddle" alt="">&nbsp;**[tty7](https://github.com/l0ng-ai/tty7)**. Someone else's Rust terminal for coding agents, which I use on Windows and Mac. The maintainers have merged [five of my pull requests](https://github.com/l0ng-ai/tty7/pulls?q=is%3Apr+author%3Aspragginsdesigns+is%3Amerged), including [a shortcut to the agent that's been waiting longest](https://github.com/l0ng-ai/tty7/pull/1164).
- <img src="./assets/icons/tab-sweep.webp" width="18" height="18" align="absmiddle" alt="">&nbsp;**[Tab Sweep](https://github.com/spragginsdesigns/tab-sweep)**. A Chrome extension that clears the tab groups coding agents leave behind.
- <img src="./assets/icons/react-steam-deck.svg" width="18" height="18" align="absmiddle" alt="">&nbsp;**[react-steam-deck](https://github.com/spragginsdesigns/react-steam-deck)**. A React component that puts your game on a Steam Deck's screen, with no dependencies.
- <img src="./assets/icons/neon-mcp.svg" width="18" height="18" align="absmiddle" alt="">&nbsp;**[Neon Postgres MCP server](https://github.com/spragginsdesigns/neon-pg-mcp-server)**. Lets an AI assistant inspect and query several databases, with read-only queries kept apart from writes.

<details>
<summary><strong>Client work and other projects</strong></summary>

<br>

- <img src="./assets/icons/two-cities.webp" width="18" height="18" align="absmiddle" alt="">&nbsp;**[Two Cities Off Road](https://twocitiesoffroad.com/)**. A site for a local fabrication shop. The owner edits the parts catalog and can see when the changes are live.
- <img src="./assets/icons/constrong.webp" width="18" height="18" align="absmiddle" alt="">&nbsp;**[Constrong](https://github.com/spragginsdesigns/constrong)**. A concrete contractor's site I built with Jay.
- <img src="./assets/icons/filesteward.svg" width="18" height="18" align="absmiddle" alt="">&nbsp;**[FileSteward AI](https://filesteward-ai.vercel.app/)**. An Android file manager in early access. The AI proposes changes and you approve each one.
- <img src="./assets/icons/formup.webp" width="18" height="18" align="absmiddle" alt="">&nbsp;**[FormUp](https://github.com/spragginsdesigns/soccer-team-management)**. Player assessments and rosters for youth soccer coaches.
- <img src="./assets/icons/cut-loose.webp" width="18" height="18" align="absmiddle" alt="">&nbsp;**[Cut Loose](https://spragginsdesigns.itch.io/cut-loose)**. An Unreal Engine game I made for the 2026 Epic AI MegaJam, with AI-assisted code.
- <img src="./assets/icons/ghostcount.svg" width="18" height="18" align="absmiddle" alt="">&nbsp;**[Ghostcount](https://github.com/spragginsdesigns/ghostcount)**. A hackathon tool that checks ledger balances against the assets behind them.

</details>

## Before LineCrush

I drove a truck before I got into software. Later I taught JavaScript and React at Bitwise and built websites for local businesses.

## Get in touch

Email me at [spragginsdesigns@gmail.com](mailto:spragginsdesigns@gmail.com) or message me on [LinkedIn](https://www.linkedin.com/in/spragginsdesigns/). My [résumé](https://www.spragginsdesigns.xyz/resume) has the full work history.
