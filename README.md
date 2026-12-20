[![Austin Spraggins · Senior Software Engineer](./assets/sierra.svg)](https://www.spragginsdesigns.xyz/)

<p align="center">
  <a href="https://www.spragginsdesigns.xyz/work"><strong>Portfolio</strong></a> &nbsp; · &nbsp;
  <a href="https://www.spragginsdesigns.xyz/resume"><strong>Résumé</strong></a> &nbsp; · &nbsp;
  <a href="https://www.spragginsdesigns.xyz/blog">Engineering notes</a> &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/spragginsdesigns/">LinkedIn</a> &nbsp; · &nbsp;
  <a href="mailto:spragginsdesigns@gmail.com">Email me</a>
</p>

A web development job at a Fresno gelato shop introduced me to Jay Raynor. Together we built **LineCrush**, a paid sports research platform. As co-founder and former CTO, I started the codebase and built the first iOS and Android apps in SwiftUI and Kotlin.

I'm looking for a full-time engineering role where I can write **Python and TypeScript**, work directly with users and build tools that help other engineers ship.

## Shipped

<table>
<tr>
<td width="33%" valign="top">
<a href="https://www.spragginsdesigns.xyz/work/linecrush"><img src="./assets/linecrush.webp" width="100%" alt="LineCrush stadium artwork"></a>
<br><strong><a href="https://www.linecrush.com/">LineCrush</a></strong><br>
Sports research across 14 sports. I used Postgres notifications to push live updates to the web, Telegram and Discord.
<br><br><a href="https://www.spragginsdesigns.xyz/work/linecrush#trading-infrastructure">Preventing duplicate trades</a>
</td>
<td width="33%" valign="top">
<a href="https://www.spragginsdesigns.xyz/work/sureword"><img src="./assets/sureword.webp" width="100%" alt="SureWord Bible study artwork"></a>
<br><strong><a href="https://sureword.app/">SureWord</a></strong><br>
I built a Bible study app for web, Android, iPhone, iPad and Mac. The model picks the verses and the server inserts the exact text.
<br><br><a href="./engineering/sureword-membership/README.md">Replay a refund reversal</a>
</td>
<td width="33%" valign="top">
<a href="https://www.spragginsdesigns.xyz/work/game-development"><img src="./assets/games.webp" width="100%" alt="Gunmetal Orbit spacecraft"></a>
<br><strong><a href="https://store.steampowered.com/app/4975430">Gunmetal Orbit</a></strong><br>
I took a Godot game from first playable build to Steam in 67 days, then brought it to <a href="https://apps.apple.com/app/id6835639113">iPhone and iPad</a>.
<br><br><a href="https://www.spragginsdesigns.xyz/work/game-development#export-testing">How 27 errors got past CI</a>
</td>
</tr>
</table>

## How I kept coding agents from losing work

In September, a Claude worker resumed 22 seconds after a pause. By then, cleanup had deleted its checkout. I changed recovery so the worker returns to the same session and working tree, including unpushed commits and test logs. [Replay the failure and fix in Python](./engineering/linecrush-agent-fleet/replay_resume.py).

I built **[C2](https://www.spragginsdesigns.xyz/work/linecrush#c2)** to connect each issue to its Claude Code or Codex run, commits and release checks. I moved the workers onto a shared API first. That let me migrate **about 19,000 issues from Linear in 12 days** while the agents kept working.

From June 23 through December 19, 2026, the fleet completed **15,348 of 16,712 jobs**. Of those completed jobs, **71.5%** finished on the first attempt and **11,791** had a recorded commit link.

[Follow a subscriber request into an iOS release](./engineering/linecrush-agent-fleet/README.md) · [Run the dependency tests](./engineering/linecrush-agent-fleet/test_dependencies.py) · [See the numbers](https://github.com/spragginsdesigns/spraggins-portfolio/blob/b0c087f474281965aadc099cb4868fc12932e9cf/src/data/engineering-record.json#L2426-L2436)

## Open source and developer tools

- **[tty7](https://github.com/l0ng-ai/tty7/pulls?q=is%3Apr+author%3Aspragginsdesigns+is%3Amerged)** · Five merged Rust contributions. I added [Kimi Code](https://github.com/l0ng-ai/tty7/pull/694) and a [shortcut to the longest-waiting agent](https://github.com/l0ng-ai/tty7/pull/1164), and fixed [terminal input after SSH](https://github.com/l0ng-ai/tty7/pull/877), [relative file links](https://github.com/l0ng-ai/tty7/pull/1361) and [authenticated update checks](https://github.com/l0ng-ai/tty7/pull/1371).
- **[Tab Sweep](https://github.com/spragginsdesigns/tab-sweep)** · Claude Code and Codex kept leaving saved tab groups in Chrome. I built an extension that removes groups by name when they close. [Chrome Web Store](https://chromewebstore.google.com/detail/tab-sweep/akmhckjnngnifamllnccppgceofgamlk)
- **MCP servers** · I built tools for agents to query [Neon Postgres](https://github.com/spragginsdesigns/neon-pg-mcp-server) and search the web with [Perplexity](https://github.com/spragginsdesigns/perplexity-mcp-server).

## Two more problems I worked on

**[SaveALife CPR](./engineering/savealife-registration/README.md)** · Two locations can run the same course on the same day. My Python service on AWS Lambda matches each Bookeo reservation to the right Canadian Red Cross roster, verifies enrollment and emails staff through Amazon SES.

**[FileSteward AI](./engineering/filesteward-file-review/README.md)** · What if another app changes a file after you approve a batch rename? My Kotlin app checks each file again just before writing and reports exactly what it skipped. [Run the four cases](./engineering/filesteward-file-review/test_review.py).
