"""Builds scripts/posting/plan.json: what goes out when, with the caption for each app, from the scripts/captions-*.md files.

    python scripts/posting/make_plan.py <commit id that holds the videos> <commit id that holds the Golf Town videos>
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SHA, GOLF_SHA = sys.argv[1:3]
URL = "https://raw.githubusercontent.com/bayoonpar/town-story-engine/%s/finished_videos/%s.mp4"
read = lambda n: open(os.path.join(ROOT, "scripts", n), encoding="utf-8").read()


def one_file(name, n):
    """A series with all its captions in one file (tennis, swimming, boxing)."""
    part = re.search(r"## (?:Part|Episode) %d:.*?(?=\n## (?:Part|Episode)|\Z)" % n, read("captions-%s.md" % name), re.S).group(0)
    b = {k: v.strip() for k, v in re.findall(r"\*\*(.+?)\*\*[^\n]*\n(.*?)(?=\n\*\*|\Z)", part, re.S)}
    title, desc = b["YouTube Shorts"].split("\n", 1)
    pin = b["Pinned comment"]
    return b["TikTok"], title.strip(), desc.strip(), b["Instagram Reels"], {"tiktok": pin, "youtube": pin, "instagram": pin}


def series(name, n):
    t = read("captions-%s-%d.md" % (name, n))
    s = {k.strip(): v.strip() for k, v in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", t, re.S | re.M)}
    cut = lambda x: [p.strip() for p in x.split("Pinned comment:")]
    (tt, p1), (yt, p2), (ig, p3) = cut(s["TikTok"]), cut(s["YouTube Shorts"]), cut(s["Instagram Reels"])
    title, desc = re.match(r"Title:\n(.+?)\n\s*Description:\n(.*)", yt, re.S).groups()
    return tt, title.strip(), desc.strip(), ig, {"tiktok": p1, "youtube": p2, "instagram": p3}


def golf(n):
    return series("episode", n)


GOLF = {2: "albatross", 3: "hole_nineteen", 4: "dont_yell_fore", 5: "the_last_mulligan"}
FOOT = {2: "two_yellows", 3: "offside_trap", 4: "penalties", 5: "full_time"}
rows = []
for n in range(1, 6):
    rows.append(("Tennis %d" % n, "2027-01-%02dT12:00:00Z" % n, "tennis_%d" % n, one_file("tennis", n)))
    rows.append(("Basketball %d" % n, "2027-01-%02dT19:00:00Z" % (n + 4), "travelling_%d" % n, series("travelling", n)))
    rows.append(("Swimming %d" % n, "2027-01-%02dT12:00:00Z" % (n + 5), "Swimming_Episode_%d" % n, one_file("swimming", n)))
    rows.append(("Boxing %d" % n, "2027-01-%02dT17:00:00Z" % (n + 8), "boxing_%d" % n, one_file("boxing", n)))
for n in range(2, 6):
    rows.append(("Mini Golf %d" % n, "2027-01-%02dT17:00:00Z" % (n - 1), "mini_golf_%d" % n, series("mini-golf", n)))
    rows.append(("Football %d" % n, "2027-01-%02dT19:00:00Z" % (n - 1), FOOT[n], series("football", n)))
for n in range(2, 6):
    rows.append(("Golf Town %d" % n, "2027-01-%02dT17:00:00Z" % (n + 3), GOLF[n], golf(n)))
plan = [dict(name=a, when=w, video=URL % (GOLF_SHA if a.startswith("Golf Town") else SHA, v), tiktok=c[0], youtube_title=c[1], youtube_description=c[2],
             instagram=c[3], pinned=c[4]) for a, w, v, c in sorted(rows, key=lambda r: r[1])]
for p in plan:
    p["apps"] = ["youtube", "instagram"] if p["name"] == "Golf Town 2" else ["tiktok", "youtube", "instagram"]      # TikTok had it twice already (the A/B test)
json.dump(plan, open(os.path.join(HERE, "plan.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
assert len({p["when"] for p in plan}) == len(plan), "two videos at the same time"
for p in plan:
    assert len(p["youtube_title"]) <= 100 and "Pinned" not in p["tiktok"] + p["instagram"] + p["youtube_description"]
    print(p["when"], p["name"], "|", p["youtube_title"], "|", len(p["tiktok"]), len(p["youtube_description"]), len(p["instagram"]))
