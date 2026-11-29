---
name: sports-ticker
description: Live sports scores, game details, standings and team schedules from ESPN. Use for any question about a game, score, result, standings, or when a team plays next (NFL, NBA, MLB, NHL, soccer, F1, college).
---

# Sports Ticker

Get live sports data by running the bundled script `scripts/espn.py`, found in this skill's
folder. It needs only Python 3 (standard library) and network access to `site.api.espn.com`.
No API key is needed.

Always fetch fresh data. Never answer a score, result or standings question from memory,
because games change minute by minute.

## Commands

Run from this skill's directory (or use the script's full path):

```bash
python3 scripts/espn.py scores <league> [YYYYMMDD]   # scoreboard; today if no date
python3 scripts/espn.py game <league> <event_id>      # live detail: line score, drives/plays, leaders
python3 scripts/espn.py standings <league>            # standings or league table
python3 scripts/espn.py team <league> <team>          # record, last 5 results, next games
python3 scripts/espn.py leagues                       # list league codes
```

Add `--json` to any command for the raw ESPN response when you need a field the summary omits.

League codes: `nfl nba mlb nhl wnba mls epl laliga seriea bundesliga ligue1 ucl uel ligamx f1
ncaaf ncaab ncaaw`.

`<team>` accepts a name, nickname, city or abbreviation (`lakers`, `LAL`, `los angeles lakers`,
`arsenal`, `yankees`). Multi-word names work without quotes.

## Answering questions

1. Work out the league from the team or sport. If a team name is ambiguous across sports
   ("Rangers", "Cardinals", "Giants", "Kings", "Panthers"), use the conversation context; if there
   is none, ask which one they mean.
2. Choose the command:
   - "What's the score / who's winning / how's the game going" → `scores <league>`, find the
     game, then `game <league> <id>` for live detail if they want more than the score.
   - "How did X do last night" → `team <league> <team>` (recent results), or `scores <league> <date>`.
   - "When do X play next" → `team <league> <team>`.
   - "Standings / table / who's first" → `standings <league>`.
   - "What's on today" with no league → run `scores` for the 2-3 leagues in season (late
     November: NFL, NBA, NHL, college football and basketball, European soccer).
3. Lines marked `LIVE` are games in progress. Times from `team` are UTC; convert to the user's
   time zone if you know it, otherwise say ET or UTC explicitly.
4. Reply with the answer first, in a short readable form: scores and game status, not raw output.
   Mention the current period and clock for live games.

## If the request fails

If the script says it couldn't reach ESPN, the sandbox's network does not allow
`site.api.espn.com`. Tell the user once:

- In Claude apps: Settings → Capabilities → code execution network access, add
  `site.api.espn.com` to the allowed domains (or allow all domains).
- In Claude Code on the web: add `site.api.espn.com` to the cloud environment's allowed domains.

Then, if web search is available, use it as a fallback and say the result may lag the live game.
Never make up scores.
