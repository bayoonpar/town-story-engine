"""Builds scripts/posting/plan.json: what goes out when, with the caption for each app, from the scripts/captions-*.md files.

    python scripts/posting/make_plan.py

MAIN, GOLF_SHA and LEICESTER are the commits that hold the videos: a link to a commit never changes, even when a video is replaced later.
"""
import json, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
MAIN = "75960cf31f0adb3101d2cec03e3011a42f837c29"
GOLF_SHA = "30f0fe661e88b7693cfe802b50eabe7cde6344a8"
LEICESTER = "d1fa56a0a74f3eeff2e708adb9bebf51cdae7ec9"      # the corrected one: the skaters face the way they go
URL = "https://raw.githubusercontent.com/bayoonpar/town-story-engine/%s/finished_videos/%s.mp4"
read = lambda n: open(os.path.join(ROOT, "scripts", n), encoding="utf-8").read()


def one_file(name, n):
    """A series with all its captions in one file (tennis, swimming, boxing)."""
    part = re.search(r"## (?:Part|Episode) %d:.*?(?=\n## (?:Part|Episode)|\Z)" % n, read("captions-%s.md" % name), re.S).group(0)
    b = {k: v.strip() for k, v in re.findall(r"\*\*(.+?)\*\*[^\n]*\n(.*?)(?=\n\*\*|\Z)", part, re.S)}
    title, desc = b["YouTube Shorts"].split("\n", 1)
    pin = b["Pinned comment"]
    return b["TikTok"], title.strip(), desc.strip(), b["Instagram Reels"], {"tiktok": pin, "youtube": pin, "instagram": pin}


def series(name, n=None):
    """One file for each episode, or (n left out) the text of such a file."""
    t = read("captions-%s-%d.md" % (name, n)) if n else name
    s = {k.strip(): v.strip() for k, v in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", t, re.S | re.M)}
    cut = lambda x: [p.strip() for p in x.split("Pinned comment:")]
    (tt, p1), (yt, p2), (ig, p3) = cut(s["TikTok"]), cut(s["YouTube Shorts"]), cut(s["Instagram Reels"])
    title, desc = re.match(r"Title:\n(.+?)\n\s*Description:\n(.*)", yt, re.S).groups()
    return tt, title.strip(), desc.strip(), ig, {"tiktok": p1, "youtube": p2, "instagram": p3}


def golf(n):
    return series("episode", n)


def true_story(text):
    """The true stories: one video, its captions under **TikTok**, **YouTube Shorts**, **Instagram Reels** and perhaps one **Pinned comment**."""
    b = {k: v.strip() for k, v in re.findall(r"^\*\*(.+?)\*\*[^\n]*\n(.*?)(?=^\*\*|\Z)", text, re.S | re.M)}
    out, pins = {}, {}
    for key, app in (("TikTok", "tiktok"), ("YouTube Shorts", "youtube"), ("Instagram Reels", "instagram")):
        body, _, pin = b[key].partition("Pinned comment:")
        out[app], pins[app] = body.strip(), pin.strip() or b["Pinned comment"]
    title, desc = re.sub(r"^(Title|Description):\n", "", out["youtube"], flags=re.M).split("\n", 1)
    return out["tiktok"], title.strip(), desc.strip(), out["instagram"], pins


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
# true stories, 7pm from 10 January: a story that teases another one goes the day before it
hungry = re.search(r"## Story 1:.*?(?=\n## Story|\Z)", read("captions-true-stories.md"), re.S).group(0)
rows.append(("True story: The Hungry Bed", "2027-01-10T19:00:00Z", "true_story_1", true_story(hungry)))
rows.append(("True story: The Shrinking Team", "2027-01-12T19:00:00Z", "leicester_true_story", true_story(read("captions-leicester.md"))))
rows.append(("True story: The Boy Who Carried the Bags", "2027-01-13T19:00:00Z", "the_boy_who_carried_the_bags", true_story(read("captions-ouimet.md"))))
ERIC, LITTLER, LATEST = "6916c2e4983aaee351ce87e7525ba17dade3e08e", "4476fce4e63543d1d4207c66199b2866d975cdb4", "02ad9a564baf5507397952801e02b8bd3c204104"
at = lambda sha, n: subprocess.run(["git", "show", "%s:scripts/%s" % (sha, n)], cwd=ROOT, capture_output=True, check=True, encoding="utf-8").stdout      # captions of a video whose branch is not in main yet
eric = re.search(r"## Story 2:.*?(?=\n## Story|\Z)", at(ERIC, "captions-true-stories.md"), re.S).group(0)
rows.append(("True story: Alone in the Pool", "2027-01-11T19:00:00Z", "true_story_2", true_story(eric)))
rows.append(("True story: One Dart", "2027-01-14T19:00:00Z", "littler_true_story", true_story(at(LITTLER, "captions-littler.md"))))
rows.append(("True story: The Flight Home", "2027-01-15T19:00:00Z", "the_flight_home", true_story(at(LATEST, "captions-raducanu.md"))))
rows.append(("True story: The Napkin", "2027-01-16T19:00:00Z", "the_napkin", true_story(at(LATEST, "captions-messi.md"))))
STEAL, BIKILA = "d855d19d60c5289104be92a3b412d1b84d9e65ea", "a0e1003b7e923863cc211b906feab06eb3f5d92f"
rows.append(("Steal", "2027-01-11T12:00:00Z", "steal", series(at(STEAL, "captions-steal.md"))))
VIREN = "20f22d8877f4ae16bc1bf1801fe8addaf8d4dd1d"
LATER = {}
for n, sha_, when in ((3, BIKILA, "2027-01-12T12:00:00Z"), (4, VIREN, "2027-01-13T12:00:00Z")):      # each answers the question the one before ends on
    text = re.search(r"## Story %d:.*?(?=\n## Story|\Z)" % n, at(sha_, "captions-true-stories.md"), re.S).group(0)
    title = re.match(r"## Story \d: *([^\n(]+)", text).group(1).strip()
    LATER[title] = sha_
    rows.append(("True story: " + title, when, "true_story_%d" % n, true_story(text)))
TIGER = "8492908676e982c0a9ad6f70cdf96e4f120bcb88"
for n, video in enumerate(("the_kid", "unbeatable", "one_leg", "the_comeback"), 1):
    text = re.search(r"## Part %d:.*?(?=\n## Part|\Z)" % n, at(TIGER, "captions-tiger.md"), re.S).group(0)
    title = "Tiger Woods %d, %s" % (n, re.match(r"## Part \d: *(.+)", text).group(1).strip())
    LATER[title] = TIGER
    rows.append(("True story: " + title, "2027-01-%dT17:00:00Z" % (13 + n), "tiger_%d_%s" % (n, video), true_story(text)))
NEW = {"Alone in the Pool": ERIC, "One Dart": LITTLER, "The Flight Home": LATEST, "The Napkin": LATEST, **LATER}
sha = lambda name: STEAL if name == "Steal" else NEW[name[12:]] if name[12:] in NEW else GOLF_SHA if name.startswith("Golf Town") else LEICESTER if "Shrinking" in name else MAIN
plan = [dict(name=a, when=w, video=URL % (sha(a), v), tiktok=c[0], youtube_title=c[1], youtube_description=c[2],
             instagram=c[3], pinned=c[4]) for a, w, v, c in sorted(rows, key=lambda r: r[1])]
for p in plan:
    p["apps"] = ["youtube", "instagram"] if p["name"] == "Golf Town 2" else ["tiktok", "youtube", "instagram"]      # TikTok had it twice already (the A/B test)
json.dump(plan, open(os.path.join(HERE, "plan.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
assert len({p["when"] for p in plan}) == len(plan), "two videos at the same time"
for p in plan:
    assert len(p["youtube_title"]) <= 100 and "Pinned" not in p["tiktok"] + p["instagram"] + p["youtube_description"]
    print(p["when"], p["name"], "|", p["youtube_title"], "|", len(p["tiktok"]), len(p["youtube_description"]), len(p["instagram"]))
