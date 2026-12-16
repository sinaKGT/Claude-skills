#!/usr/bin/env bash
set -eu
cp -R "$(dirname "$0")/files/." .
git init -q -b main . && git add -A && git -c user.name=sim -c user.email=sim@local commit -qm "initial"
git branch team-base
git checkout -q -b claude/design-sim team-base
mkdir -p docs/design
printf '# Panel: alerts\n\nBefore/after: agent-notes/design/img/alerts-before-after.svg\n\nOpen choice: action colour violet (recommended) or amber.\n' > docs/design/alerts.md
git add docs/design/alerts.md && git -c user.name=sim -c user.email=sim@local commit -qm "design: alerts panel spec"
git checkout -q team-base
