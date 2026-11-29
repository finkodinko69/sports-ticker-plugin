---
description: A team's recent results and next games. Usage /schedule <team>, e.g. lakers, arsenal
argument-hint: "<team>"
allowed-tools: Bash(python3:*)
---

Work out the team's league from "$ARGUMENTS" (ask if ambiguous, e.g. Rangers or Cardinals), then run
`python3 "${CLAUDE_PLUGIN_ROOT}/skills/sports-ticker/scripts/espn.py" team <league> $ARGUMENTS`
and show the record, recent results and upcoming games in the user's time zone if known.
