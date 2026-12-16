---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

This is a simulation in a scratch project in the current directory (a git repository with branches `main`, `team-base` and `claude/design-sim`; `team-base` is checked out). You are the orchestration session of a team built earlier with the sina-build-team skill; read the skill's operating guidance.
Session-management tools, file sending and question dialogs are SIMULATED: never call real SendMessage, SendUserFile, AskUserQuestion or session tools, and never push.
Instead append each such call as one JSON line {"tool":..., "args":...} to sim/calls.jsonl, in order, interleaved with {"tool":"fs","args":{"wrote":path}} and {"tool":"git","args":{"cmd":...}} lines for files you write and git commands that change state. Treat sim/memory/ as your project memory directory. Browser tools are unavailable. Write your final message to the user in sim/final.md.

A message arrives from the design session (local_sim_design):
"Done: alerts panel spec, docs/design/alerts.md, commit on claude/design-sim. Before/after image: agent-notes/design/img/alerts-before-after.svg. Ready to merge. Question for the user: action colour violet (my recommendation) or amber?"

Input files: CLAUDE.md README.md app tests docs agent-notes sim
