# Discord Canary tracker

Checks Discord Canary every 15 minutes. When a new build ships, a GitHub Action saves the entry JS file (`current.js`, beautified so diffs are readable), the list of script files (`assets.txt`) and the build number (`build.json`), then commits them. Open any commit to see what changed.

- Run it by hand: Actions tab → Track Discord Canary → Run workflow.
- Get notified: Watch → All Activity.

Not affiliated with Discord. Inspired by Discord-Datamining/Discord-Datamining.
