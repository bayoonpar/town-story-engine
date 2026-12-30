"""Helper for scripts that write a plan.json from the voice's real word times (see examples/albatross/make_plan.py).

    from plan_writer import B, open_clip, save
    open_clip(clip)                       # reads timings.json
    b = B("exact words of the line.", "golf_green")
    b.at(chip=(0, 0, 0)).do("chip", "wave", b.w(2)).shot(0, "chip", "close", 10)
    save(cast, extras)                    # checks that every word was used, writes plan.json
b.w(N, offset) = seconds from the beat's start at its N-th word.
"""
import json
import os

beats, cursor, tm, SCRIPT, CLIP = [], 0, None, [], ""


def open_clip(clip):
    global tm, SCRIPT, CLIP
    CLIP = clip
    tm = json.load(open(os.path.join(clip, "timings.json")))
    SCRIPT = tm["words"]


def save(cast, extras, **top):
    assert cursor == len(SCRIPT), "words left over: %r" % SCRIPT[cursor:]
    json.dump(dict(cast=cast, extras=extras, beats=beats, **top), open(os.path.join(CLIP, "plan.json"), "w"), indent=1)
    print(len(beats), "beats", sum(len(x["shots"]) for x in beats), "shots")


def rise(t, h, d=0.9, z0=0.0):
    return [[round(t, 3), z0], [round(t + d, 3), h]]


class B:
    def __init__(self, text, set_, life=(0, 0), **kw):
        global cursor
        ws = text.split()
        assert [w.strip('"') for w in SCRIPT[cursor:cursor + len(ws)]] == [w.strip('"') for w in ws], (text, SCRIPT[cursor:cursor + len(ws)])
        self.t0 = 0.0 if not beats else tm["times"][cursor][0]
        self.times = [t[0] for t in tm["times"][cursor:cursor + len(ws)]]
        cursor += len(ws)
        self.end = (tm["times"][cursor][0] if cursor < len(SCRIPT) else tm["duration"]) - self.t0
        self.d = dict(text=" ".join(SCRIPT[cursor - len(ws):cursor]), set=set_, life=list(life), place={}, do=[], shots=[], **kw)
        self.boxes = {}
        beats.append(self.d)

    def w(self, i, off=0.0):
        """Seconds from the beat's start at word i."""
        return round(max(0.0, self.times[i] - self.t0 + off), 3)

    def at(self, **who):
        self.d["place"].update({k: list(v) for k, v in who.items()})
        return self

    def do(self, who, verb, t=0.0, **kw):
        self.d["do"].append(dict(who=who, do=verb, at=round(t, 3), **kw))
        return self

    def shot(self, t, on, size="medium", az=0, height="chest", **kw):
        if isinstance(on, tuple):                       # (x, y, z, width, depth, height): frame that box
            nm = "spot%d" % len(self.boxes)
            self.boxes[nm] = on
            self.d.setdefault("frames", []).append(dict(name=nm, pos=list(on[:3]), size=list(on[3:])))
            on = "prop:" + nm
        self.d["shots"].append(dict(at=round(t, 3), on=on, size=size, az=az, height=height, world_az=True, **kw))
        return self

    def ball(self, *legs, show=0.0, scale=1.25):
        """legs: (t0, t1, (x, y, z), (x, y, z), arc height) one after the other."""
        path = []
        for (a, b, p, q, h) in legs:
            n = max(2, int((b - a) * 24))
            for i in range(n + 1):
                u = i / n
                t = a + (b - a) * u
                if path and t <= path[-1][0]:
                    continue
                z = p[2] + (q[2] - p[2]) * u + 4 * h * u * (1 - u) + 0.36 * scale
                path.append([round(t, 3), round(p[0] + (q[0] - p[0]) * u, 3), round(p[1] + (q[1] - p[1]) * u, 3), 0, round(z, 3),
                             round(-600 * t % 360, 1)])
        self.d.setdefault("props", []).append(dict(prop="golf_ball", name="ball", pos=list(legs[0][2]), path=path, show=show, scale=scale))
        return self

    def prop(self, lib, pos, **kw):
        self.d.setdefault("props", []).append(dict(prop=lib, pos=list(pos), **kw))
        return self

    def bird(self, id, style, **kw):
        self.d.setdefault("turkeys", []).append(dict(id=id, style=style, **kw))
        return self

    def sign(self, text, pos, t, hide=None, size=1.0, color="#facc15"):
        d = dict(text=text, pos=list(pos), show=round(t, 3), size=size, color=color)
        if hide is not None:
            d["hide"] = round(hide, 3)
        self.d.setdefault("signs", []).append(d)
        return self

    def fx(self, kind, t, x, y, z, *size):
        self.d.setdefault("fx", []).append([kind, round(t, 3), x, y, z, *size])
        return self

    def sfx(self, name, t, g=0.6):
        self.d.setdefault("sfx", []).append([name, round(t, 3), g])
        return self


def rise(t, h, d=0.9, z0=0.0):
    return [[round(t, 3), z0], [round(t + d, 3), h]]
