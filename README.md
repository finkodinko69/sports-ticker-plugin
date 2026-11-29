# Sports Ticker Plugin for Claude Code

Live sports scores, standings, and schedules in Claude chats and Claude Code. Powered by ESPN's free public API: no API keys, no signup, no cost.

## Supported Leagues

| League | Command | Coverage |
|--------|---------|----------|
| NFL | `nfl` | Scores, standings, schedules |
| NBA | `nba` | Scores, standings, schedules |
| MLB | `mlb` | Scores, standings, schedules |
| NHL | `nhl` | Scores, standings, schedules |
| WNBA | `wnba` | Scores, standings, schedules |
| MLS | `mls` | Scores, standings, schedules |
| Premier League | `epl` | Scores, standings, schedules |
| La Liga | `laliga` | Scores, standings, schedules |
| Serie A | `seriea` | Scores, standings |
| Bundesliga | `bundesliga` | Scores, standings |
| Champions League | `ucl` | Scores, schedules |
| F1 | `f1` | Race results, standings |
| NCAA Football | `ncaaf` | Scores, standings |
| NCAA Basketball | `ncaab` | Scores, standings |

## Installation

### In Claude chats (claude.ai, desktop and mobile apps)

1. Download [`dist/sports-ticker-skill.zip`](dist/sports-ticker-skill.zip).
2. In Claude, open **Settings → Capabilities** and make sure code execution is on.
3. Under code execution network access, allow `site.api.espn.com` (or all domains).
4. Under **Skills**, choose **Upload skill** and pick the zip.

Then just ask: "What's the Lakers score?"

### In Claude Code

```
/plugin install sports-ticker --marketplace finkodinko69/sports-ticker-plugin
```

On older versions, add the marketplace first:

```
/plugin marketplace add finkodinko69/sports-ticker-plugin
/plugin install sports-ticker@sports-ticker
```

## Commands

### `/scores [league]`

Get live and recent scores.

```
/scores nba        → Today's NBA scores
/scores nfl        → Today's NFL scores
/scores epl        → Premier League scores
/scores            → Scores across all active leagues
```

**Output:**
```
NBA Scores, Sat, Mar 1
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  BOS 112  -  NYK 108    FINAL
  LAL  87  -  GSW  92    4Q 3:42
  MIA  45  -  PHI  51    HALFTIME
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### `/standings <league>`

Get current league standings.

```
/standings nba     → NBA conference standings
/standings epl     → Premier League table
/standings mlb     → MLB division standings
```

### `/schedule <team>`

Get a team's recent results and upcoming games.

```
/schedule lakers    → Lakers schedule
/schedule cowboys   → Cowboys schedule
/schedule arsenal   → Arsenal schedule
/schedule NYY       → Yankees schedule
```

## Natural Language

You can also just ask naturally:

- "What's the NBA score?"
- "How did the Lakers do last night?"
- "When do the Cowboys play next?"
- "Show me Premier League standings"
- "Who's winning the Celtics game?"

## How It Works

This plugin uses ESPN's free public API endpoints. No authentication required and no cost. Data is fetched in real time by `skills/sports-ticker/scripts/espn.py`, a Python script that uses only the standard library.

## Requirements

- Python 3
- Network access to `site.api.espn.com`

## License

MIT
