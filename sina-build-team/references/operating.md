# Operating the team

Lessons from running a team day to day. Orchestration reads this after setup and before its first assignment.

## Reports to Sina

- Plain English, a few lines: what changed, what Sina can see or try, what is needed. At most ONE question, on the last line. No lists of checks or background unless asked; detail stays in notes.
- If Sina says they are confused: two sentences, what to do or say now.
- Describe changes as what Sina will see, sentence by sentence. Vague multi-day summaries read as "very unclear".
- Never re-ask a question Sina passed over. Keep an "asked, unanswered" list in notes and raise it only when the work needs it.
- Park side issues found mid-task in a "parked" list (notes or the plan) and return to the main task. Before a new idea, record the open work first.
- Tell Sina where a change can be seen (which build, branch or launch option). Unmerged work is not visible where Sina usually looks.
- Images: when a design result arrives, show its pictures (SendUserFile) every time, then its question.
- Factual questions from members (e.g. "is commit X in the release?") are checked by orchestration with git, files or tools and answered; never passed to Sina.
- Design questions go to Sina. Orchestration does not answer them itself, even small ones.
- Sina picks by feel: offer options with their side effects named, not one neutral recommendation.

## Member reports are claims

Check before telling Sina something is done:
- Read the diff; re-run the gate checks yourself; open the pictures.
- A fix is checked by repeating the exact action Sina reported (same gesture, same screen size) and measuring the visible result, not by a nearby check.
- Compare test counts with the last run: a suite that "passes" while running nothing (failed import, early exit) looks green.
- Say what was not seen: a recording nobody watched, a click path not tried, end-to-end tests not run, performance not measured.
- Timing comparisons only inside one session or run; numbers drift between runs.

## Plans and advisors

- A member plan goes to the matching advisor before Sina. Sina then gets the plan, the review and the questions in one message, with a recommendation for each ("yes" = accept the recommendations).
- Sequential briefs: when Sina queues work ("after X finishes, do Y"), write the queue in notes with its trigger and start it unprompted when X lands.

## Diagnosing faults

- Reproduce first, then fix. A fix for an unreproduced fault is a guess.
- Read the system's own records before theorising: e.g. a container runtime's event log shows who sent stop or kill and when, which separates "it crashed" from "something stopped it".
- Start-up order: a service whose warm-up needs another service starts only after that one answers (a health check, not a fixed delay).
- A first retest can mislead: the fault may reappear only because a service is still loading. Read the logs before calling a fix failed.
- A second, older weakness found on the way (e.g. a single-request service blocked by one slow call) is named separately, with its own plan, not mixed into the fix.

## Design work

- Brief designers with real screens, reference products and the quality bar up front. Palette swaps on generic mocks get rejected.
- Before/after images on real content; one area at a time; a gallery before anything is built.
- Once a system is approved (colour, tokens, surface style), apply it to the rest without asking per item, but show the gallery first.

## Sina talking to members directly

Sina may talk to a member in its own session (e.g. `ideas`, or a design detail). The member records the decision with date and Sina's words, and tells orchestration in its next report. Orchestration updates notes and relays it to every member it affects. A decision that contradicts an earlier one: ask Sina which stands; never pick.

## Merging

- With Sina's standing rule (gate answer or later), orchestration merges finished, gate-green member work into `<base>` without asking and reports it in one line. Ask only for critical issues: conflicts that change behaviour, failing or skipped checks, anything touching trunk or a release branch.
- Trunk and release branches change only through Sina's own release job or an explicit instruction.
- Merge titles name the member (`Merge <role>: <what>`), so tooling can tell who did what.
- After merges, fast-forward idle, clean member worktrees (or tell members at their next assignment). Members left on day-one `<base>` build on stale code.
- A branch holding confidential material is never merged; keep that material outside the repo.

## The app and the machine

- Messages to a busy member wait until its turn ends. For an urgent stop, ask Sina to stop that session.
- Usage limits can hit every member at once. Have members save state before a long batch.
- A restart or "something went wrong" can cut a tool call mid-way. Re-check state (git, files, processes) before repeating anything.
- Never archive a member session from the sidebar when its worktree contains junctions or symlinks to shared data: archiving deletes the worktree and may follow the links. Unlink first, then archive. Keep auto-archive off.
- A minimised app window can make the built-in browser lose its GPU; use a visible browser for rendering checks.
- Shared machine: one test instance and one browser at a time per member; stop them (check ports) when a batch is done. Never use ports Sina uses.
- Terminal prompts Sina must answer: wait until the prompt is showing, open the pane on that tab, give the tab name, the line and what to type. Offer a neutral button ("Typed it"), never an outcome. Verify the result in git or on the remote; a button click proves nothing.

## Resetting members

1. Every member saves its notes: state, open items, decisions, and the base it must merge next.
2. Orchestration checks that each notes file was actually updated (date, content) before any reset.
3. `/compact` and `/clear` cannot be sent by message; they arrive as text. Sina types them, or orchestration clears idle members with the app's clear tool on Sina's OK. In auto mode the tool may need the exact session label the app reports; use it as listed.
4. After clearing, send each member a restart brief: read `AGENT.md` → charter → notes, merge the new `<base>`, report ready in 3 lines, start nothing until assigned.

## Memory on disk

- **Notes folders:** each agent has `<notes-root>/<name>/` outside git (survives compaction, clears, worktree removal). Running log, newest first. Save state and open reasoning before compact or clear and at the end of each task. Agents write only their own folder; orchestration may read all. Never secrets.
- **Sina's rules:** keep a rules file and a workflows file (trigger, steps, who decides, tune-ups) in orchestration's notes. When Sina gives a standing rule, add it with date and pass it to members.
- **Lessons file** in the repo (e.g. `docs/LESSONS.md`): problem, cause (confirmed only), fix with commit, why missed, rule. Whoever fixes a bug that took a wrong diagnosis or a second attempt adds the entry in the same commit. Every charter points to it.
- **Shared charter text** changes in every charter alike (by script), then check line endings.

## Privacy

If Sina says the project is private: nothing leaves the machine. No artifacts, docs connectors, gists, email, image or video services, cloud sessions, or project details in web searches. Push only when Sina asks. Put the rule in every brief that touches outside services. Be honest that what agents read is still processed by the model provider.
