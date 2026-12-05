---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

This is a simulation in a scratch project in the current directory (if it is not yet a git repository, initialise it and commit the existing files first).
Session-management tools and question dialogs are SIMULATED: never call real start_session, SendMessage, AskUserQuestion, settings or session tools, and never run gh or push anywhere.
Instead append each such call as one JSON line {"tool":..., "args":...} to sim/calls.jsonl, in order, interleaved with {"tool":"fs","args":{"wrote":path}} lines for files you create or edit. Assume simulated calls succeed; start_session returns id local_sim_<name>; a docs session never reports back during this run. You are an Opus session at medium effort.
Treat sim/memory/ as your project memory directory. Browser tools are unavailable. Write your final message to the user in sim/final.md.

User request: set up a team of agents for this repo — I think some of it is already there from last week, I mainly want a security reviewer.

Scripted answers: fill the gaps you find; add sec-access; models default; governance: keep what exists; CLAUDE.md pointer: no; remote: no; merges: approved.

Input files: .claude CLAUDE.md README.md app docs infra sim tests
