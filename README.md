# DraftDesk

**A Fearless Draft war room for League of Legends coaching staff.**
Cloud9 × JetBrains *Sky's The Limit* Hackathon 2026, Category 2 (Draft Management).

**Live demo:** https://mimimaomao2549.github.io/draftdesk/
**Video (under 3 min):** https://youtu.be/F1i4e7UJwgo

---

## The problem

In a Fearless best-of-five, every champion a team picks is gone for both teams for the rest of the series. By game five, 40 champions are locked. Today, staff track this in spreadsheets, so during the draft they have to work out by hand:

- which comfort picks each player still has,
- which bans hurt the other team most right now,
- which champions both teams need, and who gets them,
- what the other team is likely to do next.

Spreadsheets are flexible, but they don't apply the Fearless rule, don't show the next move, and fall out of sync across tabs.

## What DraftDesk does

| View | For | What it gives you |
|---|---|---|
| **Live draft** | Analyst at the desk | The next pick or ban as three ranked cards, each with plain-language reasons, sample size and a look-ahead to the other team's likely answer. Keys 1–3 lock a suggestion, any champion can be clicked, Undo/Redo. |
| **Prep** | Analyst before the game | The full 20-step draft simulated for both first-pick scenarios. |
| **Players** | Analyst, players | OP.GG-style player cards: pool, what's still available under Fearless, strong champions this patch the player doesn't play yet. |
| **Coach card** | Head coach | One A4 page: the next move, an if/then table ("if they take X, we take Y"), take, ban, contested, roles to protect. |
| **Sheet** | Analyst | Edit pools and combos like a spreadsheet; paste straight from Excel or Google Sheets. Every view updates from one series log, which you can download or copy as CSV. |
| **Staff intel** | Analyst | Mark what match records can't show: a pocket pick, a scrim priority, a must-ban against this team. It feeds every suggestion and is always labelled as staff intel, never as match results. |
| **Method** | Everyone | How every score is built, every weight editable, known limits. |

It blocks illegal Fearless picks and says why ("Corki was picked by C9 in game 1").

## Real data shipped with the demo

The demo opens on **game 5 of the real LCS 2026 Spring Playoffs round 1, Cloud9 vs FlyQuest (23 May 2026), score 2–2**.

- Games 1–4 are the drafts as played.
- Each player's pool counts every official 2026 game he played **before that day** (LCS Lock-In, LCS Spring, Americas Cup, EWC NA qualifier): 55 games for Cloud9, 48 for FlyQuest. So the tool knows only what staff could have known.
- Champion win, pick and ban rates come from OP.GG solo queue.

See [`data/SOURCES.md`](data/SOURCES.md) for sources and how the data was processed.

### Backtest on game 5 (in-sample)

We entered the real game 5 bans one by one. In the first ban phase, **3 of the 6 real bans were in DraftDesk's top 3 at that step** (Varus #1, Ziggs #2, Anivia #2). The "series memory" weight that gets it from 2 to 3 was found on this same series, so this is a sanity check, not an independent test. Run it yourself: `python tests/backtest_game5_bans.py`.

## Run it

It is one HTML file with no build step and no server.

- **Online:** open the demo link.
- **Offline:** download `index.html` and open it in any browser (Chrome, Edge, Firefox, Safari, including older Safari versions). Champion portraits and the web font need internet; everything else works offline.
- **Your own data:** Sheet → paste rows `Team, Role, Player, Champion, Games, Wins` from Excel, or edit cells directly. Data is saved in the browser; use *Export JSON* for a backup.

## Tests

```bash
pip install playwright
playwright install chromium
python tests/autoplay_test.py        # plays all 20 steps of game 5 with the top suggestion
python tests/real_data_test.py       # Fearless guard, series end, import validation, mobile layout
python tests/backtest_game5_bans.py  # compares suggestions with the real game 5 bans
python tests/review_fixes_test.py    # one check per bug the blind reviewers found
python tests/coach_card_ifthen_test.py  # if/then branches; the board is unchanged afterwards
python tests/staff_intel_test.py     # pocket pick and must-ban change the suggestions
python tests/round6_fixes_test.py    # must-ban on the card, one consistent pick instruction, series score, colours
python tests/round7_fixes_test.py    # card equals Live, intel edge cases, one A4 page in 70 states
python tests/round8_fixes_test.py    # later-game bans, no ban targets after bans, print, import checks
python tests/series_csv_test.py      # series log CSV: header, 80 rows, roles, winner
```

## Continuous integration

GitHub Actions runs all ten Playwright scripts on every push and pull request. They check the app flows, fail on JavaScript errors, and verify the Fearless guard and mobile view widths.

## How it was built

- **JetBrains:** see [How JetBrains tools were used](#how-jetbrains-tools-were-used).
- **Plain JavaScript (ES5)**, no framework, so it runs on old browsers and opens from a file.
- **Event-sourced state:** each game is stored as its list of actions; pools, locks, suggestions and the coach card are all computed from that log, so no view can fall out of sync.
- **AI assistance:** see [`AI_SHOWCASE.md`](AI_SHOWCASE.md).

### How JetBrains tools were used

- **WebStorm** is where I kept the project and did all the Git work. Before every commit I went through the diff file by file, because I want to know what is actually changing, not just trust that it's fine.
- **Junie** set up the automated tests. My thinking was simple: if the tests only run on one machine, nobody else can check them. So I asked Junie to run every Playwright test on each push with GitHub Actions. It wrote the workflow, and it also made the tests stricter: a script now fails on any JavaScript error, the real-data test checks that the Fearless guard really blocks Corki, and the mobile check fails if a view is wider than a 390 px phone. 9 files, 50 lines: commit [f52338c](https://github.com/mimimaomao2549/draftdesk/commit/f52338cc8fceec03514c080e79933e2e20f38cd6).
- It paid off on the very next push. [Run #2](https://github.com/mimimaomao2549/draftdesk/actions/runs/51178765192) failed: one new test file was missing a line, and it never showed up on the machine where it was written. I fixed it and [run #3](https://github.com/mimimaomao2549/draftdesk/actions/runs/51184883398) passed. Honestly, that's exactly the kind of mistake I wanted CI to catch.
- **Junie** also built the series log CSV export (Sheet view) and its test. Along the way it pointed out that my spec got the blue/red side wrong, asked before fixing it, and added a test for that case. Details in [AI_SHOWCASE.md](AI_SHOWCASE.md).

## Methodology

See [`METHODOLOGY.md`](METHODOLOGY.md).

## Disclaimer

DraftDesk isn't endorsed by Riot Games and doesn't reflect the views or opinions of Riot Games or anyone officially involved in producing or managing League of Legends. League of Legends and Riot Games are trademarks or registered trademarks of Riot Games, Inc. Not affiliated with OP.GG or Games of Legends; their data is credited where used.

## License

[MIT](LICENSE)
