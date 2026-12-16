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

## After

- Verify on the remote (`git ls-remote`, tags, CI result) before saying "released".
- The release job may delete the work folder or branch that was `<base>`. Set the new `<base>`, re-point launch entries and shortcuts that used it, and tell members, charters and memory at their next assignment.
- List any member branch deliberately left out (e.g. confidential) so it is not mistaken for lost work.
