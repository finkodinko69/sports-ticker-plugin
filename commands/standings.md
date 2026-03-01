---
name: standings
description: Get current league standings. Usage: /standings <league>. Supports nba, nfl, mlb, nhl, epl, laliga, and more.
argument-hint: "<league> e.g. nba, nfl, mlb"
allowed-tools:
  - Bash
  - Read
---

Fetch and display current standings for a sports league from ESPN's public API.

## Instructions

1. **Parse the league argument**. A league is required. Map to ESPN paths:

| Alias | Sport Path | League Path |
|-------|-----------|-------------|
| nba | basketball | nba |
| nfl | football | nfl |
| mlb | baseball | mlb |
| nhl | hockey | nhl |
| wnba | basketball | wnba |
| mls | soccer | usa.1 |
| epl, premier-league | soccer | eng.1 |
| laliga | soccer | esp.1 |
| seriea | soccer | ita.1 |
| bundesliga | soccer | ger.1 |
| f1 | racing | f1 |
| ncaaf | football | college-football |
| ncaab | basketball | mens-college-basketball |

2. **If no league specified**, ask "Which league? (nba, nfl, mlb, nhl, epl, etc.)"

3. **Fetch standings**:
```bash
curl -s "https://site.api.espn.com/apis/v2/sports/{sport}/{league}/standings"
```

4. **Parse and format** the standings data. The response contains `children[]` with conference/division groupings. Each group has `standings.entries[]` with team data and stats.

Key stats to extract:
- `wins` — Win count
- `losses` — Loss count
- `winPercent` — Win percentage
- `streak` — Current streak
- `gamesBack` — Games behind leader
- `points` — Points (soccer leagues)

5. **Format output** as a clean table:

For US leagues (W-L format):
```
NBA Eastern Conference
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 #  Team              W    L    PCT   GB
 1  CLE Cavaliers    51   14   .785   -
 2  BOS Celtics      47   18   .723   4
 3  NYK Knicks       43   22   .662   8
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

For soccer leagues (Points format):
```
Premier League Standings
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 #  Team              W   D   L   GD   PTS
 1  Liverpool        22   7   2  +41   73
 2  Arsenal          19   8   4  +36   65
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

6. **Show all divisions/conferences** in the response, clearly labeled.

## Examples

**User**: `/standings nba`
**Action**: Fetch NBA standings, show Eastern and Western Conference tables

**User**: `/standings epl`
**Action**: Fetch Premier League table, show full standings with points

**User**: `/standings`
**Action**: Ask user which league they want standings for
