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

**My prompt to Junie:**

> This repo is a single-file web app (index.html) with seven Playwright scripts in tests/.
> Please:
> 1. Make every script in tests/ exit with a non-zero code when the page reports any JavaScript error (each script prints ERR followed by a list; fail when that list is not empty).
> 2. In tests/real_data_test.py, also fail if the Fearless guard message does not appear after typing Corki, or if any view is wider than 390 px on the mobile page.
> 3. Add .github/workflows/tests.yml that runs on every push and pull request: set up Python 3.12, pip install playwright, run "playwright install --with-deps chromium", then run all seven scripts.
> 4. Run the scripts locally and fix anything in tests/ that stops them from running.
> 5. Add a short "Continuous integration" section to README.md that says what the workflow checks.
> Do not change index.html. Do not commit or push.

(Copied from Junie's saved session log.)

**What it changed** (commit [f52338c](https://github.com/mimimaomao2549/draftdesk/commit/f52338cc8fceec03514c080e79933e2e20f38cd6), 9 files, 50 lines):

- Added `.github/workflows/tests.yml`: GitHub Actions installs Playwright and Chromium and runs every test script on each push and pull request.
- Made the tests able to fail: each script now exits with an error when the page throws a JavaScript error, instead of only printing it.
- Added real checks to `real_data_test.py`: the Fearless guard message must appear for Corki, and no view may be wider than 390 px on a phone.
- Added a "Continuous integration" section to the README.

**What I checked before committing:** Junie ran all seven scripts locally first, and all passed. Then I read the diff of every file in WebStorm and left untracked files out of the commit. I didn't want to commit something I couldn't explain. The first CI run passed ([run #1](https://github.com/mimimaomao2549/draftdesk/actions/runs/51153067322)).

**Why it mattered:** the point of tests is that someone else can verify them, not just me. On the next push, CI caught a broken test file that had passed on the machine where it was written ([run #2](https://github.com/mimimaomao2549/draftdesk/actions/runs/51178765192) failed, [run #3](https://github.com/mimimaomao2549/draftdesk/actions/runs/51184883398) passed after the fix).

### Second task: a CSV export, and Junie corrected my spec

I gave Junie a real feature next (I wrote the prompt together with Claude): download or copy the whole series log as a CSV, one row per ban or pick, plus a test that checks the file against the real data (80 rows, first row game 1, step 1, FlyQuest bans Orianna). The prompt also said what not to touch: no ES2015+ syntax, no change to scoring or draft logic, no commit.

Junie did it in 10 lines of `index.html` and a new test, and ran all ten test scripts. Then it pushed back on my spec. I had told it that the team picking first is the blue side. Junie pointed out that the app stores the side separately, and the "C9 side" button can change it without changing first pick, so the CSV would show the wrong side while Live and the coach card showed the right one. It asked before changing anything. I said yes, and it switched to the stored side and added a test for exactly that case.

That's the part I wanted to show. The useful thing wasn't the 10 lines, it was that Junie read the code well enough to tell me my rule was wrong, and asked instead of guessing. I still read the whole diff and re-ran the tests before committing.

## What we decided ourselves

- The product scope: a draft war room for the analyst plus a one-page card for the head coach.
- Using a real series (game 5 at 2–2) as the demo, and limiting player pools to games before that day.
- Which reviewer findings to fix and which to record as limits.
- The voice-over and the video.
