"""Everything for one day of YouTube by hand: copies the videos with simple names and prints the words to paste.

    python scripts/posting/day.py 2027-01-02 <folder> [--skip-first]

--skip-first leaves out the day's first video (that one is uploaded through Windsor: one a day on the free trial).
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
day, out = sys.argv[1:3]
rows = [p for p in json.load(open(os.path.join(HERE, "plan.json"), encoding="utf-8")) if p["when"].startswith(day) and "youtube" in p["apps"]]
if "--skip-first" in sys.argv:
    rows = rows[1:]
os.makedirs(out, exist_ok=True)
for p in rows:
    sha, path = re.search(r"town-story-engine/(\w{40})/(.+)", p["video"]).groups()
    f = os.path.join(out, re.sub(r"\W+", "_", p["name"]).strip("_") + ".mp4")
    with open(f, "wb") as h:
        subprocess.run(["git", "show", sha + ":" + path], cwd=ROOT, stdout=h, check=True)
    print("FILE", f, os.path.getsize(f))
for p in rows:
    print("\n%s: schedule for %s\n\nTITLE\n%s\n\nDESCRIPTION\n%s\n\nPINNED COMMENT\n%s\n" % (p["name"].upper(), p["when"][11:16], p["youtube_title"], p["youtube_description"], p["pinned"]["youtube"]))
