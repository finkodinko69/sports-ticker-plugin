---
name: schedule
description: Get upcoming schedule for a team. Usage: /schedule <team>. Use team name or abbreviation (e.g. lakers, NYK, arsenal).
argument-hint: "<team> e.g. lakers, NYK, arsenal, cowboys"
allowed-tools:
  - Bash
  - Read
---

Fetch and display the upcoming schedule for a specific sports team from ESPN's public API.

## Instructions

1. **Parse the team argument**. Resolve the team name to a league and ESPN team code.

### Team Resolution

Map common team names/abbreviations to their ESPN identifiers:

**NBA Teams:**
| Name | Code | | Name | Code |
|------|------|-|------|------|
| Hawks | atl | | Celtics | bos |
| Nets | bkn | | Hornets | cha |
| Bulls | chi | | Cavaliers/Cavs | cle |
| Mavericks/Mavs | dal | | Nuggets | den |
| Pistons | det | | Warriors | gs |
| Rockets | hou | | Pacers | ind |
| Clippers | lac | | Lakers | lal |
| Grizzlies | mem | | Heat | mia |
| Bucks | mil | | Timberwolves/Wolves | min |
| Pelicans | no | | Knicks | ny |
| Thunder | okc | | Magic | orl |
| 76ers/Sixers | phi | | Suns | phx |
| Trail Blazers/Blazers | por | | Kings | sac |
| Spurs | sa | | Raptors | tor |
| Jazz | uta | | Wizards | was |

**NFL Teams:**
| Name | Code | | Name | Code |
|------|------|-|------|------|
| Cardinals | ari | | Falcons | atl |
| Ravens | bal | | Bills | buf |
| Panthers | car | | Bears | chi |
| Bengals | cin | | Browns | cle |
| Cowboys | dal | | Broncos | den |
| Lions | det | | Packers | gb |
| Texans | hou | | Colts | ind |
| Jaguars | jax | | Chiefs | kc |
| Raiders | lv | | Chargers | lac |
| Rams | lar | | Dolphins | mia |
| Vikings | min | | Patriots | ne |
| Saints | no | | Giants | nyg |
| Jets | nyj | | Eagles | phi |
| Steelers | pit | | 49ers | sf |
| Seahawks | sea | | Buccaneers/Bucs | tb |
| Titans | ten | | Commanders | wsh |

**MLB Teams:**
| Name | Code | | Name | Code |
|------|------|-|------|------|
| Diamondbacks/D-backs | ari | | Braves | atl |
| Orioles | bal | | Red Sox | bos |
| Cubs | chc | | White Sox | cws |
| Reds | cin | | Guardians | cle |
| Rockies | col | | Tigers | det |
| Astros | hou | | Royals | kc |
| Angels | laa | | Dodgers | lad |
| Marlins | mia | | Brewers | mil |
| Twins | min | | Mets | nym |
| Yankees | nyy | | Athletics/A's | oak |
| Phillies | phi | | Pirates | pit |
| Padres | sd | | Giants | sf |
| Mariners | sea | | Cardinals | stl |
| Rays | tb | | Rangers | tex |
| Blue Jays | tor | | Nationals | wsh |

**Premier League Teams (common):**
| Name | Code |
|------|------|
| Arsenal | ars |
| Aston Villa | avl |
| Chelsea | che |
| Liverpool | liv |
| Man City | mci |
| Man United | man |
| Tottenham/Spurs | tot |
| Newcastle | new |
| West Ham | whu |

2. **If team is ambiguous** (e.g., "Rangers" = NHL NYR or MLB TEX, "Cardinals" = NFL ARI or MLB STL), ask the user which sport they mean.

3. **If team not recognized**, suggest: "I don't recognize that team. Try a team name like 'lakers', 'cowboys', or 'arsenal'."

4. **Fetch team schedule**:
```bash
curl -s "https://site.api.espn.com/apis/site/v2/sports/{sport}/{league}/teams/{code}" | jq '{
  team: .team.displayName,
  record: (.team.record.items[0].summary // "No record"),
  nextGames: [.team.nextEvent[]? | {
    name: .name,
    date: .date,
    venue: .competitions[0].venue.fullName,
    broadcast: (.competitions[0].broadcasts[0].names[0] // "TBD"),
    status: .status.type.description
  }]
}'
```

5. **Also fetch recent results** if available:
```bash
curl -s "https://site.api.espn.com/apis/site/v2/sports/{sport}/{league}/teams/{code}/schedule" | jq '[.events[-5:] | .[] | {
  name: .name,
  date: .date,
  score: (.competitions[0].competitors | map("\(.team.abbreviation) \(.score // "")") | join(" - ")),
  result: .competitions[0].status.type.description
}]'
```

6. **Format output**:
```
Los Angeles Lakers (38-27)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Recent Results:
  Feb 26  LAL 118 - BOS 112  FINAL
  Feb 24  LAL  98 - MIA 103  FINAL
  Feb 22  LAL 121 - SAC 108  FINAL

Upcoming:
  Mar  1  vs Golden State Warriors    7:30 PM  ESPN
  Mar  3  @ Denver Nuggets            9:00 PM  TNT
  Mar  5  vs Phoenix Suns             7:00 PM  -
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## Examples

**User**: `/schedule lakers`
**Action**: Fetch Lakers team info and schedule, show recent results + upcoming games

**User**: `/schedule arsenal`
**Action**: Resolve to Premier League, fetch Arsenal schedule

**User**: `/schedule NYY`
**Action**: Resolve NYY to Yankees (MLB), fetch schedule
