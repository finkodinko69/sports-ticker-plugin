---
name: scores
description: Get live sports scores. Usage: /scores [league]. Supports nba, nfl, mlb, nhl, mls, epl, laliga, f1, ncaaf, ncaab, and more.
argument-hint: "[league] e.g. nba, nfl, mlb"
allowed-tools:
  - Bash
  - Read
---

Fetch and display live sports scores from ESPN's public API.

## Instructions

1. **Parse the league argument** from the user's input. Map it to the correct ESPN sport/league path:

| Alias | Sport Path | League Path |
|-------|-----------|-------------|
| nba | basketball | nba |
| nfl | football | nfl |
| mlb | baseball | mlb |
| nhl | hockey | nhl |
| wnba | basketball | wnba |
| mls | soccer | usa.1 |
| epl, premier-league | soccer | eng.1 |
| laliga, la-liga | soccer | esp.1 |
| seriea, serie-a | soccer | ita.1 |
| bundesliga | soccer | ger.1 |
| ligue1, ligue-1 | soccer | fra.1 |
| ucl, champions-league | soccer | uefa.champions |
| ligamx, liga-mx | soccer | mex.1 |
| f1, formula1 | racing | f1 |
| ncaaf, college-football | football | college-football |
| ncaab, college-basketball | basketball | mens-college-basketball |

2. **If no league specified**, check today's games across NBA, NHL, and MLB (the leagues most likely in season). Show all of them.

3. **Fetch scores** using:
```bash
curl -s "https://site.api.espn.com/apis/site/v2/sports/{sport}/{league}/scoreboard"
```

4. **Parse the JSON response** with jq to extract game data:
```bash
curl -s "https://site.api.espn.com/apis/site/v2/sports/{sport}/{league}/scoreboard" | jq -r '
  (.leagues[0].abbreviation // "SPORTS") as $league |
  (.day.date // "Today") as $date |
  "\($league) Scores \u2014 \($date)\n\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501",
  (.events[] |
    (.competitions[0].competitors | sort_by(.homeAway) | reverse) as $teams |
    "  \($teams[0].team.abbreviation) \($teams[0].score // "-")\t-  \($teams[1].team.abbreviation) \($teams[1].score // "-")\t\(.status.type.shortDetail)"
  ),
  "\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501"
'
```

5. **Display the output** directly to the user. If there are no games, say "No {league} games scheduled today."

6. **For games in progress**, highlight them. Include the quarter/period/inning and clock if available.

## Examples

**User**: `/scores nba`
**Action**: Fetch NBA scoreboard, display all games with scores and status

**User**: `/scores`
**Action**: Fetch NBA + NHL + MLB scoreboards (whichever are in season), display combined

**User**: `/scores epl`
**Action**: Fetch Premier League scoreboard, display all matches
