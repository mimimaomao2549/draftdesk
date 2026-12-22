# Data sources

`c9-fly-2026-spring-playoffs.json` holds the data that DraftDesk opens with.

## Series

LCS 2026 Spring Playoffs, round 1, Cloud9 vs FlyQuest, 23 May 2026, Fearless Draft, patch 16.10. Cloud9 won 3–2.
Source: Games of Legends (gol.gg), game pages 78676–78680.

| Game | Blue side | Winner |
|---|---|---|
| 1 | FlyQuest | Cloud9 |
| 2 | Cloud9 | Cloud9 |
| 3 | Cloud9 | FlyQuest |
| 4 | FlyQuest | FlyQuest |
| 5 | FlyQuest | Cloud9 (left open in the app as the live game) |

Bans are in their real order. The source lists each team's picks by role, so for games 1–4 the order of picks inside a pick phase is reconstructed; which team picked which champion is exact.

## Rosters

- Cloud9: Thanatos (top), Blaber (jungle), APA (mid), Zven (bot), Vulcan (support)
- FlyQuest: Gakgos (top), Gryffinn (jungle), Quad (mid), Massu (bot), Cryogen (support)

## Pools

Every official 2026 game each player played before 23 May 2026, from each player's gol.gg match list (season S16): LCS 2026 Lock-In, LCS 2026 Spring, Americas Cup 2026, EWC 2026 Qualifier NA. KeSPA Cup 2025 games were excluded. Cloud9 players: 55 games each; FlyQuest players: 48 games each.

Format: `[team, role, champion, games, wins]`.

## Combos

Pairs that the same team played together (same game) at least 3 times in those games, found by matching the five players' rows by date, game length and match.

## Solo queue statistics

OP.GG, ranked solo queue, Emerald+, all regions. TOP and JGL: patch 16.24, fetched 18 Dec 2026. MID, BOT and SUP: cached copy of patch 16.21 from 25 Oct 2026, without ban rates. The 1–5 tier badges are DraftDesk's own ranking of those numbers within each role.

Games of Legends and OP.GG are credited as sources; DraftDesk is not affiliated with either.
