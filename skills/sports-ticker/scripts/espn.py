#!/usr/bin/env python3
"""Live sports data from ESPN's public API. Standard library only.

Usage:
  espn.py scores <league> [YYYYMMDD]      Scoreboard (today by default)
  espn.py game <league> <event_id>         Live detail for one game
  espn.py standings <league>               League standings / table
  espn.py team <league> <team>             Record, recent results, next games
  espn.py leagues                          List supported league codes

Add --json to any command to print the raw ESPN JSON instead.
"""
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

SITE = "https://site.api.espn.com/apis/site/v2/sports"
V2 = "https://site.api.espn.com/apis/v2/sports"

LEAGUES = {
    "nfl": ("football", "nfl"),
    "nba": ("basketball", "nba"),
    "mlb": ("baseball", "mlb"),
    "nhl": ("hockey", "nhl"),
    "wnba": ("basketball", "wnba"),
    "mls": ("soccer", "usa.1"),
    "epl": ("soccer", "eng.1"),
    "laliga": ("soccer", "esp.1"),
    "seriea": ("soccer", "ita.1"),
    "bundesliga": ("soccer", "ger.1"),
    "ligue1": ("soccer", "fra.1"),
    "ucl": ("soccer", "uefa.champions"),
    "uel": ("soccer", "uefa.europa"),
    "ligamx": ("soccer", "mex.1"),
    "f1": ("racing", "f1"),
    "ncaaf": ("football", "college-football"),
    "ncaab": ("basketball", "mens-college-basketball"),
    "ncaaw": ("basketball", "womens-college-basketball"),
}
ALIASES = {
    "premier-league": "epl", "premierleague": "epl", "pl": "epl",
    "la-liga": "laliga", "serie-a": "seriea", "ligue-1": "ligue1",
    "champions-league": "ucl", "europa-league": "uel", "liga-mx": "ligamx",
    "formula1": "f1", "formula-1": "f1",
    "college-football": "ncaaf", "cfb": "ncaaf",
    "college-basketball": "ncaab", "cbb": "ncaab",
}

RAW = False


def die(msg):
    print(msg)
    sys.exit(1)


def league_path(code):
    key = code.lower()
    key = ALIASES.get(key, key)
    if key not in LEAGUES:
        die(f"Unknown league '{code}'. Supported: {', '.join(LEAGUES)}")
    return LEAGUES[key]


def fetch(url, params=None):
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "sports-ticker/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as e:
        die(f"ESPN returned HTTP {e.code} for {url}")
    except (urllib.error.URLError, OSError) as e:
        die(
            f"Couldn't reach ESPN ({e}). If this runs in a sandbox, the host "
            "site.api.espn.com must be allowed in its network settings."
        )
    if RAW:
        print(json.dumps(data, indent=2))
        sys.exit(0)
    return data


def g(obj, *keys, default=None):
    """Safe nested get through dicts and list indexes."""
    for k in keys:
        try:
            obj = obj[k]
        except (KeyError, IndexError, TypeError):
            return default
    return obj if obj is not None else default


def team_line(c):
    abbr = g(c, "team", "abbreviation") or g(c, "athlete", "shortName") or "?"
    rec = g(c, "records", 0, "summary")
    score = c.get("score", "")
    if isinstance(score, dict):
        score = score.get("displayValue", "")
    return abbr, score, rec


def cmd_scores(code, date=None):
    sport, league = league_path(code)
    params = {"dates": date} if date else None
    data = fetch(f"{SITE}/{sport}/{league}/scoreboard", params)
    name = g(data, "leagues", 0, "abbreviation") or code.upper()
    events = data.get("events", [])
    day = g(data, "day", "date") or date or "today"
    print(f"{name} scores, {day}")
    if not events:
        print(f"No {name} games on this date.")
        return
    for ev in events:
        comp = g(ev, "competitions", 0, default={})
        status = g(ev, "status", "type", "shortDetail") or ""
        state = g(ev, "status", "type", "state")  # pre / in / post
        tag = "LIVE " if state == "in" else ""
        if sport == "racing":
            print(f"  {tag}{ev.get('name')}  [{status}]  id={ev.get('id')}")
            for c in sorted(comp.get("competitors", []), key=lambda c: c.get("order", 99))[:10]:
                print(f"     {c.get('order', '')}. {g(c, 'athlete', 'displayName', default='?')}")
            continue
        comps = comp.get("competitors", [])
        away = next((c for c in comps if c.get("homeAway") == "away"), g(comps, 0, default={}))
        home = next((c for c in comps if c.get("homeAway") == "home"), g(comps, 1, default={}))
        a, a_s, a_r = team_line(away)
        h, h_s, h_r = team_line(home)
        if state == "pre":
            line = f"{a} ({a_r or '-'}) @ {h} ({h_r or '-'})"
        else:
            line = f"{a} {a_s} @ {h} {h_s}"
        extra = []
        situation = comp.get("situation") or {}
        if state == "in":
            if situation.get("downDistanceText"):
                extra.append(situation["downDistanceText"])
            if g(situation, "lastPlay", "text"):
                extra.append("Last: " + situation["lastPlay"]["text"])
        tv = g(comp, "broadcasts", 0, "names", 0)
        if state == "pre" and tv:
            extra.append(tv)
        print(f"  {tag}{line}   [{status}]  id={ev.get('id')}")
        for e in extra:
            print(f"     {e}")


def cmd_game(code, event_id):
    sport, league = league_path(code)
    data = fetch(f"{SITE}/{sport}/{league}/summary", {"event": event_id})
    comp = g(data, "header", "competitions", 0, default={})
    status = g(comp, "status", "type", "detail") or ""
    print(f"{g(data, 'header', 'league', 'abbreviation', default=code.upper())} game {event_id}: {status}")
    for c in comp.get("competitors", []):
        abbr = g(c, "team", "displayName") or g(c, "team", "abbreviation")
        lines = [ls.get("displayValue", "") for ls in c.get("linescores", [])]
        ls = f"  (by period: {' '.join(lines)})" if lines else ""
        print(f"  {c.get('homeAway', ''):4} {abbr}: {c.get('score', '-')}{ls}")
    # Recent plays / scoring
    plays = data.get("plays") or []
    scoring = [p for p in plays if p.get("scoringPlay")]
    if scoring:
        print("Scoring plays (latest 8):")
        for p in scoring[-8:]:
            print(f"  {g(p, 'period', 'number', default='')}Q/P {g(p, 'clock', 'displayValue', default='')}  {p.get('text', '')}")
    elif plays:
        print("Recent plays:")
        for p in plays[-5:]:
            print(f"  {p.get('text', '')}")
    for d in g(data, "drives", "previous", default=[])[-3:]:
        print(f"  Drive: {g(d, 'team', 'abbreviation', default='')} {d.get('description', '')} -> {d.get('displayResult', '')}")
    for k in data.get("keyEvents", [])[-8:]:  # soccer
        print(f"  {g(k, 'clock', 'displayValue', default='')}  {k.get('text', '')}")
    leaders = data.get("leaders") or []
    for team in leaders:
        tname = g(team, "team", "abbreviation", default="")
        for cat in team.get("leaders", [])[:3]:
            top = g(cat, "leaders", 0, default={})
            who = g(top, "athlete", "displayName", default="")
            if who:
                print(f"  {tname} {cat.get('displayName', '')}: {who} {top.get('displayValue', '')}")


def walk_groups(node, depth=0):
    if g(node, "standings", "entries"):
        yield node
    for child in node.get("children", []) or []:
        yield from walk_groups(child, depth + 1)


def cmd_standings(code):
    sport, league = league_path(code)
    data = fetch(f"{V2}/{sport}/{league}/standings")
    groups = list(walk_groups(data))
    if not groups:
        die(f"No standings available for {code} right now.")
    soccer = sport == "soccer"
    for grp in groups:
        print(f"\n{grp.get('name') or data.get('name', '')}")
        entries = grp["standings"]["entries"]

        def stat(e, name):
            for s in e.get("stats", []):
                if s.get("name") == name or s.get("type") == name:
                    return s.get("displayValue", "")
            return ""

        if sport == "racing":
            for i, e in enumerate(entries, 1):
                who = g(e, "athlete", "displayName") or g(e, "team", "displayName", default="?")
                print(f"  {i:>2}. {who}  {stat(e, 'championshipPts') or stat(e, 'points')}")
            continue
        if soccer:
            entries = sorted(entries, key=lambda e: int(stat(e, "rank") or 999))
            print(f"  {'#':>2}  {'Team':<24} {'GP':>3} {'W':>3} {'D':>3} {'L':>3} {'GD':>4} {'PTS':>4}")
            for i, e in enumerate(entries, 1):
                print(f"  {i:>2}  {g(e, 'team', 'displayName', default='?'):<24} {stat(e, 'gamesPlayed'):>3} "
                      f"{stat(e, 'wins'):>3} {stat(e, 'ties'):>3} {stat(e, 'losses'):>3} "
                      f"{stat(e, 'pointDifferential'):>4} {stat(e, 'points'):>4}")
        else:
            def pct(e):
                try:
                    return float(stat(e, "winPercent") or 0)
                except ValueError:
                    return 0.0
            entries = sorted(entries, key=pct, reverse=True)
            ot = sport == "hockey"
            hdr = f"  {'#':>2}  {'Team':<26} {'W':>3} {'L':>3}"
            hdr += f" {'OTL':>3} {'PTS':>4}" if ot else f" {'PCT':>5} {'GB':>5}"
            print(hdr + f" {'STRK':>5}")
            for i, e in enumerate(entries, 1):
                row = f"  {i:>2}  {g(e, 'team', 'displayName', default='?'):<26} {stat(e, 'wins'):>3} {stat(e, 'losses'):>3}"
                if ot:
                    row += f" {stat(e, 'otLosses'):>3} {stat(e, 'points'):>4}"
                else:
                    row += f" {stat(e, 'winPercent'):>5} {stat(e, 'gamesBehind'):>5}"
                print(row + f" {stat(e, 'streak'):>5}")


def find_team(sport, league, query):
    q = query.lower().strip()
    data = fetch(f"{SITE}/{sport}/{league}/teams", {"limit": 500})
    teams = [t["team"] for t in g(data, "sports", 0, "leagues", 0, "teams", default=[])]
    for t in teams:
        names = [t.get(k, "").lower() for k in ("abbreviation", "name", "shortDisplayName",
                                                  "displayName", "location", "nickname", "slug")]
        if q in names:
            return t
    for t in teams:
        if q in t.get("displayName", "").lower():
            return t
    die(f"No {league} team matches '{query}'.")


def cmd_team(code, query):
    sport, league = league_path(code)
    t = find_team(sport, league, query)
    data = fetch(f"{SITE}/{sport}/{league}/teams/{t['id']}")
    team = data.get("team", {})
    rec = g(team, "record", "items", 0, "summary", default="no record")
    standing = team.get("standingSummary", "")
    print(f"{team.get('displayName')} ({rec}) {standing}")
    sched = fetch(f"{SITE}/{sport}/{league}/teams/{t['id']}/schedule")
    events = sorted(sched.get("events", []), key=lambda e: e.get("date", ""))
    done = [e for e in events if g(e, "competitions", 0, "status", "type", "completed")]
    upcoming = [e for e in events if not g(e, "competitions", 0, "status", "type", "completed")]
    if not upcoming:
        upcoming = team.get("nextEvent", [])
    if done:
        print("Recent results:")
        for e in done[-5:]:
            comp = e["competitions"][0]
            parts = []
            for c in comp.get("competitors", []):
                s = c.get("score")
                s = s.get("displayValue", "") if isinstance(s, dict) else (s or "")
                parts.append(f"{g(c, 'team', 'abbreviation', default='?')} {s}")
            print(f"  {e.get('date', '')[:10]}  {' - '.join(parts)}")
    if upcoming:
        print("Upcoming:")
        for e in upcoming[:5]:
            comp = e["competitions"][0]
            tv = g(comp, "broadcasts", 0, "media", "shortName") or ""
            print(f"  {e.get('date', '')[:16].replace('T', ' ')} UTC  {e.get('name', '')}  {tv}  id={e.get('id')}")
    for ev in team.get("nextEvent", [])[:1]:
        state = g(ev, "competitions", 0, "status", "type", "state")
        if state == "in":
            print(f"LIVE NOW: {ev.get('name')}  (use: game {code} {ev.get('id')})")


def main(argv):
    global RAW
    if "--json" in argv:
        RAW = True
        argv = [a for a in argv if a != "--json"]
    if not argv or argv[0] in ("-h", "--help", "help"):
        print(__doc__)
        return
    cmd, args = argv[0], argv[1:]
    if cmd == "leagues":
        for k, (s, l) in LEAGUES.items():
            print(f"  {k:<11} {s}/{l}")
    elif cmd == "scores" and len(args) >= 1:
        cmd_scores(args[0], args[1] if len(args) > 1 else None)
    elif cmd == "game" and len(args) == 2:
        cmd_game(*args)
    elif cmd == "standings" and len(args) == 1:
        cmd_standings(args[0])
    elif cmd == "team" and len(args) >= 2:
        cmd_team(args[0], " ".join(args[1:]))
    else:
        print(__doc__)
        sys.exit(2)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except BrokenPipeError:
        pass
