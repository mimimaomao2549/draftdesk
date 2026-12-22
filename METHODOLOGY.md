# Methodology

## 1. Research: what coaching staff actually struggle with

We started from how draft prep works today and where it breaks:

- **Spreadsheets are the default tool.** Staff keep comfort pools, counters and notes in Excel or Google Sheets because they are flexible and everyone already knows them.
- **Fearless multiplies the bookkeeping.** Every pick removes a champion for the rest of the series, for both teams. By game 5 that is 40 champions. A sheet can list them, but it can't apply the rule, rank the next move, or warn when a player is down to his last comfort pick.
- **The head coach and the analyst need different things.** The analyst wants detail and control; the head coach wants one page during the draft.
- **Raw win rates mislead.** "100% on 3 games" looks like a fact.

## 2. Keep what spreadsheets do well, remove why they fail

| Spreadsheet strength | Kept as |
|---|---|
| Edit any cell, no training needed | The Sheet view: inline editing, paste from Excel or Sheets |
| Staff own the data | Every number is visible and editable; nothing is hidden in a model |
| Works offline, one file | One HTML file, no server, opens from disk |

| Root cause of the failure | Fix |
|---|---|
| Several tabs hold copies of the same facts, so they drift apart | One event log per game; every view is computed from it |
| The sheet doesn't know the rules | The Fearless rule and the 20-step draft order are built in; illegal picks are blocked with a reason |
| The sheet shows data, not decisions | Three ranked next moves, each with reasons in plain words |
| No sense of sample size | Every rate shows games played, a pulled-in estimate and a 95% range |

## 3. The scoring model

The model is deliberately simple, explainable and editable: every term is listed on the in-app Method page with its weight, and every weight can be changed.

- **Pool loss** for a player when a champion disappears: larger if it was his last (or one of two) remaining comfort picks in that role, × how good he is on it (0.5 + pulled-in win rate), × how central it is in what he has left (games on it ÷ average games per remaining champion, kept between 0.35 and 2).
- **Pulled-in win rate** = (wins + 2.5) ÷ (games + 5), so small samples are pulled toward 50%. The 95% range is a Wilson interval.
- **Ban value** = their pool loss − our pool loss × the chance we would have kept it, ± combo effects, + series memory.
- **Contested champions** (both teams need them) are treated as a probability, not a certainty: 40% chance of losing it, 60% if they pick before us.
- **Pick value** = comfort fit + denial of their pool + the value of securing it before a ban − the cost to our own future games, + combo and damage-mix bonuses.
- **Games still to come** = expected games left given the score, so the future weighs more at 1–1 in game 3 than at 2–0.
- **Look-ahead:** each suggestion shows our move, our own consecutive moves, and up to two likely answers from the other team; suggestions that leave one of our roles with no comfort pick are penalised.
- **Staff intel:** pocket picks and scrim priorities entered by the analyst count as pool entries (as if 4 games, 3 wins, times an editable weight) and are always labelled as staff intel; a must-ban adds twice that weight to the ban score. This is the answer to the biggest gap reviewers found: in the real game 5, Cloud9's third ban (Vayne) is invisible in match data. With no intel DraftDesk suggests Shen, Gnar, Dr. Mundo; with "FlyQuest top: pocket Vayne" entered, Vayne ranks second; marked must-ban, first.
- **If/then branches** (coach card): the other team's five likeliest next moves are each played out with their follow-ups, and our best answer to each is shown; moves with the same answer share one line. This answers the coach's question "if they take X, what do we do?" on paper.
- **Series memory** (added after testing on real data): teams re-ban the same targets across a Fearless series. Each earlier ban counts 1 if this team made it in phase 1, 0.5 in phase 2, and half of that if the other team made it; the bonus is weight × (1 − 0.5ⁿ) for that total n.
- **Take before ban:** a contested champion we can pick before the other team does gets a penalty as a ban suggestion (we could take it instead), and the coach card never lists it as both.
- **Patch strength:** champions outside any recorded pool get only a small value from OP.GG solo queue tiers, so the tool doesn't recommend random meta picks over a player's comfort.

## 4. Data

- **Series:** LCS 2026 Spring Playoffs round 1, Cloud9 vs FlyQuest, 23 May 2026 (gol.gg). Bans are in their real order. For games 1–4, the source lists picks by role, so the order of picks within a pick phase is reconstructed; the set of picks per team is exact.
- **Pools:** every official 2026 game each player played before 23 May 2026 (LCS Lock-In, LCS Spring, Americas Cup, EWC NA qualifier): 55 games for Cloud9, 48 for FlyQuest. No information from after the series is used.
- **Staff intel:** none is shipped; the demo only shows how to enter it.
- **Combos:** pairs of champions the same team played together in at least 3 of those games (for example Cloud9 Corki + Nami, 7 games, 5 wins).
- **Solo queue stats:** OP.GG, Emerald+, all regions. TOP and JGL from patch 16.24 (fetched 18 Dec 2026); MID, BOT and SUP from a cached copy of patch 16.21 (25 Oct 2026). These are later patches than the series (16.10).

## 5. Validation

- **Automated tests** (Playwright): a full 20-step auto-play with no errors, the Fearless guard, series end at 3–2, rejection of unknown champions on import, and no horizontal overflow at 390 px width.
- **Blind reviews:** independent AI reviewers (Codex and Antigravity) scored builds against a rubric for logic, design, impact and presentation. Round 1: 7.5–7.6/10; round 2: about 8.0/10; round 3 (the reviewers ran the code this time): 7.5 and 7.8/10. Each round's issues were fixed. Examples: a contested champion was treated as certainly lost, which made the tool ban its own player's pick (round 2); the coach card gave Cloud9 a pick instruction during FlyQuest's turn, the best-role lookup for solo queue tiers compared the wrong fields, and Safe mode could fall back to a champion the player had never played (round 3); round 4 (7.5–7.8 and 6.5–7.4): suggestions took up to 8.6 seconds and the Prep page 16.8 seconds because contest checks were recomputed for every champion (now cached: about 40 ms and 0.5 s), blue side was told both to take and to ban the same champion, and a win-rate display bug showed 118%; round 5 (8.2 and 7.5): the coach card asked for two bans when one was left, a hard rule never let a first-pick team ban a champion it could take (FlyQuest did exactly that with Orianna three times, so it became a penalty instead), and repeat-ban memory could suggest a champion for a role the other team had already filled; round 6 (7.8 and 7.7): an off-pool must-ban vanished from the printed card, the card could ask for two picks when one slot was left, and team colours swapped meaning between views; round 7 (7.5 and 8.1): the coach card could name a different pick than the live view, duplicate staff intel inflated a pool, and an empty new intel row already counted; round 8 (8.2 and 7.8): editing an earlier game could pick a champion that a later game had banned, the card kept listing ban targets after the bans were over, and printing from another tab could print an old card.
- **Backtest on real game 5 bans:** 2 of 6 real first-phase bans were in the top 3 before series memory, 3 of 6 after (two of them ranked first). This is in-sample.

## 6. Limits

- The model knows comfort pools, combos, solo queue strength and damage type. It does not know lane matchups, scrims, player form or team strategy beyond what staff enter.
- The other team's predicted moves are the same scoring run from their side, not a model of their coach.
- The weights are sensible defaults, not fitted on a large set of drafts.
- It suggests; the coach decides.
