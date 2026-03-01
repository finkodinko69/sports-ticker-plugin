# Sports Ticker Plugin for Claude Code

Live sports scores, standings, and schedules right in your Claude Code terminal. Powered by ESPN's free public API — no API keys, no signup, no cost.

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

### From GitHub

```bash
claude /install-plugin https://github.com/alecgutman/sports-ticker-plugin
```

### Manual

```bash
git clone https://github.com/alecgutman/sports-ticker-plugin.git ~/.claude/plugins/sports-ticker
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
NBA Scores — Sat, Mar 1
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

This plugin uses ESPN's free public API endpoints. No authentication required, no rate limits, no cost. Data is fetched in real-time via `curl` and parsed with `jq`.

## Requirements

- `curl` (pre-installed on macOS/Linux)
- `jq` (install via `brew install jq` on macOS)

## License

MIT
