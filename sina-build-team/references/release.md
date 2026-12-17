# Releases from a team

Read before advising Sina on a release, and when `<base>` is a long-lived branch.

## Before

- A feature branch that lives for weeks becomes one huge release. Offer smaller releases at natural stopping points; never push for one right before a demo or visit.
- Run the full release gate early, not on release night, including end-to-end tests with whatever flag selects them (a plain test run may deselect them all).
- Run the gate as the clean CI copy will: files outside git (vendored libraries, data, links) exist locally but not there. Tests that need them must skip cleanly without them; run once with them absent.
- End-to-end tests with fixed sleeps race on slow machines. Wait for a condition, with a time limit.
- A failure that also happens on the previous release is not from the new work: say so, then fix it before release.
- Untracked files of Sina's in a release checkout can block the release job. Ask Sina what to do with them; never move or delete them unasked.

## During

- Sina's release job may ask for typed confirmation in a terminal tab: see "Terminal prompts" in `operating.md`.
- If CI fails on the pushed branch, stop the release at its gate (stable untouched), fix on a short branch through the same job, re-run.
- An older release script on the stable branch may behave differently from the newer one on the work branch. Check which one runs.

## Hotfix (a fault found after a release)

- Through Sina's hotfix job only: a hotfix folder cut from stable → the fix with a test that fails without it → the full release gate → Sina's typed yes → a patch version tag → merged back into the development line.
- Before finishing, ask Sina to try the hotfix version for real, the way they hit the fault.
- Anything running from the hotfix folder (an app, a server, a terminal inside it) blocks the folder's removal: close it first.

## After

- Verify on the remote (`git ls-remote`, tags, CI result) before saying "released".
- The release job may delete the work folder or branch that was `<base>`. Tell Sina plainly that it is gone. Set the new `<base>`, re-point members, launch entries and shortcuts that used it, and start a fresh work branch for the next phase. Charters that name the old branch: a docs fix at `docs`' next assignment.
- List any member branch deliberately left out (e.g. confidential) so it is not mistaken for lost work.
