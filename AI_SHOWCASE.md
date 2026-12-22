# How AI was used to build DraftDesk

We used AI tools openly and at every stage. This file says which tool did what, so judges can see the workflow.

## Claude (Anthropic): research, design and implementation

- Researched how coaching staff prepare drafts today and why spreadsheets break under Fearless rules (see METHODOLOGY.md, sections 1–2).
- Wrote the single-file app, the scoring engine and the Playwright tests, and rewrote them in ES5 so the app runs on older Safari.
- Collected the real 2026 data from Games of Legends with a browser and checked every ban and pick against the game pages.
- Found two engine flaws only real data exposed, and fixed them: one-game champions outranking a player's mains, and no memory of what a team had already banned in the series.
- Recorded the screen-capture demo timed to our voice-over.

## Codex (OpenAI) and Antigravity (Google): blind reviewers

Eight rounds of blind review against a written rubric (logic, design, impact, presentation). The reviewers saw only the app, not who made it, and from round 3 on they executed the code. Overall scores out of 10 (Codex / Antigravity): round 1: 7.5 / 7.6; round 2: about 8.0 / 8.0; round 3: 7.5 / 7.8; round 4: 7.5–7.8 / 6.5–7.4; round 5: 8.2 / 7.5; round 6: 7.8 / 7.7 (the two judge personas: 8.5 and 8.1); round 7: 7.5 / 8.1; round 8: 8.2 / 7.8 (judge personas 8.3 and 8.4). Scores dipped in rounds 3–4 because the reviewers started running the code and found real bugs (an 8.6-second suggestion, a coach card that instructed Cloud9 during FlyQuest's turn). Every issue was either fixed, with a test for it, or recorded as a known limit. One claim was checked and rejected: a reviewer said the OP.GG link for Wukong should use `wukong`; opening both addresses showed `monkeyking` is the one that works.

## Junie (JetBrains)

_Fill in after step 4 of the checklist: the exact prompt you gave Junie, what it changed, and the commit link._

## What we decided ourselves

- The product scope: a draft war room for the analyst plus a one-page card for the head coach.
- Using a real series (game 5 at 2–2) as the demo, and limiting player pools to games before that day.
- Which reviewer findings to fix and which to record as limits.
- The voice-over and the video.
