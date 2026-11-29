---
description: Live scores for a league. Usage /scores [league], e.g. nba, nfl, epl
argument-hint: "[league]"
allowed-tools: Bash(python3:*)
---

Run `python3 "${CLAUDE_PLUGIN_ROOT}/skills/sports-ticker/scripts/espn.py" scores $ARGUMENTS` and
summarize the result, live games first. If no league was given, run it for the 2-3 leagues
currently in season. Follow the sports-ticker skill for details.
