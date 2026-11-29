---
description: League standings. Usage /standings <league>, e.g. nba, epl, nhl
argument-hint: "<league>"
allowed-tools: Bash(python3:*)
---

If no league was given, ask which one. Otherwise run
`python3 "${CLAUDE_PLUGIN_ROOT}/skills/sports-ticker/scripts/espn.py" standings $ARGUMENTS` and show
the tables, each conference or division labeled.
