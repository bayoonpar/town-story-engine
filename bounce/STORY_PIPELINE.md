# Story pipeline: script to finished "In this world" Short (bounce engine)

This is the template every new video follows. The smallest complete example is `examples/demo/` (script.txt +
plan.json); `python make_video.py demo` renders it. The steps are:

1. Script.
2. Voice + timings.
3. `story.py` (segments).
4. Preview.
5. Fix.
6. Final.
7. Post.

## 0. What every video needs (fixed decisions)

| area | rule |
|---|---|
| animation | Potemer-style spring animation (STYLE.md, ENGINE.md, BOUNCE_ANIMATION_GUIDE.md). Never compromise it. |
| cuts | A cut or camera change at least every 3 s. Hard cuts. A whoosh only when the place changes. |
| scenes | **Every line happens in the place the script names.** School → hallway with lockers and kids. Walking to school → sidewalk with the school behind and a bus passing. Cafeteria → counter, trays, lunch lady. "In the mirror" → bedroom with a real mirror. |
| fullness | Backgrounds are never empty. Extras walk the lanes and stand in groups (moves/crowd.py), set dressing fills every angle. Skip extras only where it makes no sense (alone in a bedroom, at night). |
| captions | ONE word at a time, lowercase. Fredoka Bold, white, thick black outline, soft shadow, pop-in. Cap height 34/540 of the width, baseline 61 % down. No speech bubbles. |
| colour | Vivid but not crunchy: `tools/grade.py` preset `vivid` (v2: slightly brighter, less contrast/saturation than v1). Applied to every frame in post. |
| music | Instrumental only: no sung words. Check a downloaded track with faster-whisper and cut around any vocals. Bed 21 dB under the voice, ducked under speech. |
| sound | Foley on everything visible: footsteps per surface, body falls, cloth, landings. Story accents (sparkle, ding, boing) on the beats. Quality samples only (assets/sfx). **No ambience beds** (street/hallway/park noise reads as hiss): `story_render.py` leaves them out unless `--ambience` is passed. |
| voice | `python make_video.py voice <name>` makes it from script.txt with the voice in settings.json (free Microsoft voice by default; Kokoro offline; ElevenLabs with a key). A recording at `audio/vo_raw.mp3` always wins. |

## 0a. The first words: "In this town" (the owner's rule, 30 Dec 2026)

Every episode starts with the words "In this town", spoken inside the first second and written big near the top of the first picture
(`story_render.py` adds the text by itself). Then the rule, with its most surprising moment already happening on screen. The top
third of the first picture stays clear for the words. `check` stops anything that opens another way.
A series the owner wants to open on "In this world" says so in its plan.json: `"opening": "In this world"`. Nothing else changes.

To give a finished video a new first line, use `bounce/tools/new_opening.py`: only the first scenes are drawn again (about 10 minutes).

## 0b. The hook: motion from frame 1 (rule 2026-11-18)

The first 1-2 s must show the rule happening AND be full of motion: the first frames are what stops the swipe.
- The line's action is visible in the first frames, not after a setup (no standing, no slow push-in on a still person).
- Something big and fast happens immediately, and it is **this story's own action** (rule 2026-11-19):
  - Design the hook from the premise. Ask: what is the most eye-catching moment of THIS rule firing? Show that.
    "Every photo makes you fall 10 feet" -> a flash goes off and the kid drops out of frame mid-pose.
    "Followers follow you" -> a flood of kids pours around a corner behind one boy.
  - It does NOT have to be someone running at or past the camera. That is one option among many and must not
    become the default. Don't repeat the previous video's hook action.
  - Other kinds of action: a fall or launch, a transformation at its peak, a crowd surging, an object crashing in,
    a reaction chain (one thing knocks over the next), a sudden reveal, a slam, a collision, a counter exploding.
    Start mid-action at its peak.
  - The test: with the sound off, does the first second make someone stop scrolling, AND hint at the rule?
- Use the strongest camera energy here: a low wide with the action crossing frame, a `kick`/`punch` on the impact,
  a whip or fast follow. One cut inside the first 1.5 s is fine; three static shots are not.
- Sound lands with it from frame 1 (whoosh, impact, sparkle on the rule), on top of the first spoken words.
- Check: export frames 1-12 of the hook segment as a strip. If any of the first 6 frames looks like a still photo,
  restage the hook.

## 0c. Viral hooks: how to design the first 2 seconds

The hook is the most important part of the video. It must stop the swipe in the first frames.

1. **Show the rule's payoff, not its setup.** Start at the most visual moment of the premise, the one that makes
   a viewer think "wait, what?". For example, if the rule were "you earn a coin per step": a kid sprints with
   coins spraying out behind him. (Example only; don't reuse.) **Every video gets its own hook action, invented
   from its premise. Never default to "character runs into or past the camera"; vary it from video to video.**
2. **Motion fills the frame within 6 frames.** Whatever action fits this premise: a fall, a launch, a crowd
   surge, a transformation in progress, a crash, a chain reaction, a reveal. Plus a camera hit on the peak (kick
   or punch).
3. **Close and tight.** Medium or close framing, a low or wide angle with depth, the subject big in frame. No
   establishing wides.
4. **Sound on frame 1.** A whoosh, impact or sparkle under the first spoken words.
5. **It connects instantly.** The action IS the rule from the first sentence, so the narration and the picture
   say the same thing within 1 s.
6. **Fast.** At least two cuts or one continuous fast move in the first 2.5 s. Nothing holds still.

In plan.json, the first beat starts its main action at "w0", in frame and close to the camera. `make_video.py check`
passes the hook if, in the first second, a person moves 2.5+ studs from where they started (run, fall, launch,
crowd surge), a moving prop with a `path` travels 2.5+ studs (crash, thrown object, vehicle), or a body changes
size (girth 0.3+). Otherwise it fails the hook and prints what it measured.

## 0d. Making and keeping new sets

When no set in `core/setinfo.py` or `render/setlib/*.json` fits the line's place, build one:

1. Create `render/setlib/<name>.py` with `build(rng, lk)`. Use the helpers from `sets.py` and `sets_school.py`:
   - `Batch` boxes;
   - `grass_mat` / `concrete_mat` / `asphalt_mat` and `checker_mat`;
   - `text`, `place(model_id, ..., occ=True)` for free-standing props;
   - `cutaway(...)` for indoor walls;
   - `school_bus`.
   Model `render/setlib/north_pole.py` on these. Actors stand around the origin and the camera comes from +y: keep
   that side clear.
2. Write `render/setlib/<name>.json` with use, look, surface, stage, lanes and spots (copy `north_pole.json`).
3. Check every catalogue model with `tools/model_preview.py` before using it, since many are broken.
4. Run `SET=<name> python bounce/run.py bounce/scenes/settest.py --sheet-only --out <tmp>` and look at the 6
   stills: full background, no camera inside props, no empty sky or void.
5. Keep it. It is now in the catalogue for every future video.

Saved sets: `north_pole` (Santa's Workshop, snow, tree, sleigh, reindeer).

## 0e. Characters

`python make_video.py cast` lists every character (picture: `assets/cast_lineup.jpg`). 33 come bundled, in real
catalogue clothing:
- **Kids:** red (Leo), mia, jax, nora, theo, zoe, ben, kai, lily, remy, tess, skye, rosa, milo, ivy, dex.
- **Adults:** mom, dad, dad_rain, teacher, principal, lunchlady, mayor, grandma, doctor, doctor_suit, fogg, gary,
  pizza_guy.
- **Christmas:** santa, mrsclaus, and the elves pip and holly.

To add a character: `python new_character.py` (see CHARACTERS.md).

## 1. Script

Use the `roblox-story-scripts` skill. In the script's beat table, name the **place** of every beat. The place
decides the set (section 3).

## 2. Voice and timings

```
python make_video.py voice <name> --target <seconds>
```

This makes `audio/vo_raw.*` (if there is none yet), tightens pauses, speeds the voice to the target length and force-aligns every word into `timings.json`.

## 3. Staging: `plan.json` (automatic) or a hand-written `story.py`

The normal path is `plan.json`: per beat, give the line, the set, the marks and the actions. `bounce/tools/plan_story.py` turns it into segments, with automatic shots, extras, a bus and sound. Its docstring is the format reference. Hand-write `story.py` only for something the verbs can't do.

### Segments on sets

`SEGMENTS = [(name, t0, t1, set_name, builder), ...]`. Each segment is one place and one beat group (0.9-8 s),
built fresh: actors, moves, shots and extras. Times in builders are absolute video seconds; `L(t)` makes them local.

### Sets (render/sets.py + render/sets_school.py; metadata in core/setinfo.py)

| set | use it for | surface | ambience |
|---|---|---|---|
| `school_hall` | inside school, lockers, between classes, running, fire drill | tile | hallway murmur |
| `school_hall_night` | same hallway after hours (lights off, moonlight, exit signs) | tile | hallway murmur |
| `cafeteria` | lunch, lunch lady, food | tile | hallway murmur |
| `school_front` | walking to school, sidewalk, bus, outside the school, street | concrete | street |
| `driveway` | home: house, front yard, driveway, mornings, family | concrete/grass | suburb |
| `bedroom` | at home inside, mirror, getting ready, alone | wood/carpet | house |
| `park` | park, playground, weekend | grass/path | park |
| `baseplate` / `baseplate_night` | abstract Roblox world, rule explainers | grass | park / night |

- Coordinates are in studs. Actors stay near the origin, inside `setinfo.get(set)["stage"]`. The default camera sits
  on the +y side.
- In `school_front` the road and the school are behind the actors (−y). In `school_hall` the hallway runs along x,
  with lockers at y = ±7.7.
- Indoor sets cut away any wall the camera is behind, so every shot angle works inside.

### Background life (moves/crowd.py)

```python
life(S, walkers=4, groups=2, seed=11, keep_out=(x0, y0, x1, y1))   # helper in story.py
crowd.walkers(S, 0, S.duration, n=8, gait="scurry", speed=7.0)     # fire drill
```

- Walkers use the set's lanes. Front-lane walkers start away from the action and walk away from it, so they never
  block the hero.
- Groups idle at the set's spots: they breathe, look around and gesture.
- Use a different seed per segment.

### Prop library (real props, 2026-11-19)

Never use a coloured box for an object the line names. Real props live in `render/proplib.py` (geometry: chunky,
bevelled, Roblox-style) and `core/propinfo.py` (sizes, which can be held, furniture surfaces per set).

- Place: `"props": [{"prop": "cookie_jar", "on": "dining_table", "x": 2}]` (sits on the table top) or
  `{"prop": "lamp_broken", "name": "lamp", "pos": [x, y, z], "yaw": 25}`. `name` is the word the line uses.
- Hold: `{"who": "leo", "do": "hold", "item": "controller", "at": "w2", "until": "w9"}` puts it in the right hand
  with the classic Roblox tool hold (arm out front). `"arm": "down"` keeps the arm at the side.
- Frame it: a shot `"on": ["leo", "prop:controller"]` or `"on": "prop:night-lights"`. `check` fails a prop the line
  names that is never clearly in frame (PROP).
- Have: controller, mug, knife, soda, toothbrush, ticket, remote, cookie, pizza_slice, homework, tray (hand);
  lamp, lamp_broken, mud, cookie_jar, plates_broken, plate_stack, pizza_box, nest, night_light, homework_desk,
  console (TV + game), skateboard, bike, swing_set, bleachers, stairs (placed).
- Add one: a builder in your story's own `render/<story>_kit.py` + a size in `bounce/parts/<story>.json` (see `bounce/parts/README.md`), then check it with
  `HANDS=1 python bounce/run.py bounce/scenes/proptest.py --fps 24 --sheet-only` (hand items) or without HANDS (all).
- Keep props off walls by ~0.8 studs (the wall is thick) and above rugs (z 0.1).

### Using the set: actions (2026-11-19)

Characters use the furniture and do the thing the line says, instead of standing in a line-up:

| verb | plan.json | notes |
|---|---|---|
| sit | `{"do": "sit", "on": "chair3"}` | seats in `core/propinfo.py` SEATS: dining_room chair1-5 (behind the table), park bench1-4, school_front bench, bedroom bed (edge); `"floor"`; `"swing1"`/`"swing2"` on a swing_set prop in the beat (hands go up on the chains) |
| stand | `{"do": "stand"}` | gets up from sitting |
| lie / sleep | `{"do": "sleep", "on": "bed"}` or `{"do": "lie", "x", "y", "z", "yaw"}` | on the back; sleep adds the closed-eye `sleep` face and breathing |
| eat | `{"do": "eat", "item": "cookie", "until": "w9"}` | hand to mouth, repeated |
| ride | `{"do": "ride", "to": [x, y], "until": "w9"}` | pedals a library bike that follows him |
| give | `{"do": "give", "to": "mia", "item": "pizza_slice"}` | they turn to each other, the item changes hands |
| hold | `{"do": "hold", "item": "controller"}` | classic Roblox tool hold (see Prop library) |

Also automatic now: everyone in a beat gets a small always-on drift (no statues between actions), and a held
reaction `pose` relaxes back to rest after ~1.6 s unless the next action comes first (`"keep": true` holds it,
`"hold": s` changes the time). New face: `sleep`. Test them with
`SET=dining_room|bedroom|park python bounce/run.py bounce/scenes/actiontest.py --fps 24 --sheet-only`.

### Moving props

`bus_pass(S, t_mid)` drives a school bus along the road behind the action, with its sound. Any converted Roblox
model can be a prop: `S.props.append(dict(kind="model", id=..., pos=..., yaw=..., path=[(t, x, y, yaw), ...]))`.
Preview models with `python bounce/tools/model_preview.py out.png <id> ...`; the catalogue is in
`assets/models/*/model.json`.

### Sound in the story

Only the accents go in the story: `sfx(S, t, "sparkle" | "ding" | "boing" | "rise" | "thud" | "fire_alarm", gain, dur=None)`.

Footsteps, falls, landings, cloth, whooshes at place changes and ambience are automatic (`tools/foley.py`). They
come from the baked events (`step`, `impact`, `land`, `takeoff`, `flop`, `up`, `sit`), the surface under each
actor and the distance to the camera.

### Automatic protections (built in, nothing to write)

- **Cutaways:** inside rooms, any wall (with everything mounted on it) and the ceiling are hidden on frames where
  the camera is behind them. Floors and ceilings run past the walls, so wide shots never see the void.
- **Occluders:** free-standing props (tables, benches, lamps, bins, vending machines; `place(..., occ=True)`) are
  hidden on frames where they stand between the camera and the shot's subject.
- **Extras:** an extra within 5.5 studs of the lens, or inside the view, nearer than the subject and within
  10 studs, is hidden for those frames (`anim._hide_blocking_extras`). Foley skips hidden extras.
- **First frame:** a segment's first shot is clamped to t = 0, so frame 1 never shows the default camera.

### Staging lessons (from the "fall for you" video)

- Mirrors: EEVEE planar reflections did not work here. Do the film trick instead: a side shot as he walks up to
  the mirror, then the reverse shot from inside the mirror (camera behind the cut-away wall, he points at us).
- Counters and tables hide people behind them. Put the lunch lady in front of the serving line.
- A slide or a run toward a low camera fills the lens. Shoot slides from the side (az ~100).
- Moving vehicles: time a pass for shots whose camera is on the +y side; never during a high wide shot that
  hangs over the road.
- Pick props with `tools/model_preview.py`. Many catalogue "rooms" are closed boxes, so build interiors.

### v3 rules (review 2026-11-18): apply to every video

- **Roblox clothing:** actors render from `assets/avatars_classic/<name>` (real catalogue shirts/pants, built by
  `tools/classic_cast.py`) when it exists; painted outfits only as a fallback (`PAINTED=1` forces them).
  New cast members get classic clothing too.
- **Textured ground:** lawns, sidewalks and roads use `sets.grass_mat / concrete_mat / asphalt_mat` (CC0 ambientCG
  textures in `assets/textures`, tinted to Roblox greens and greys). Never flat noise for ground.
- **Collisions:** run `S.collisions()` on every segment before rendering and fix every pair it reports. Falls need
  their body length (~5 studs) clear in the fall direction. Side-by-side falls need about 5 studs between them.
  Someone helping a fallen person stands ~6 studs from the faller's start mark.
- **Vehicles:** use the procedural `school_bus()` (sets_school), not catalogue vehicle models (they render broken).
  Before using any other catalogue model, check it with `tools/model_preview.py`.
- **Signs:** keep window sills, trims and other boxes out of the area in front of text.
- **Dark scenes:** night looks must keep faces readable (hall_night: ambient 0.9, lights 0.4).
- **Sound balance:** effects calibrated to peak about 5 dB over the voice RMS. Footsteps are light (walk 0.14), the
  music bed is 21 dB under the voice, ambience 26-34 dB under. Effects support the voice and never compete with it.

### Plan features added for cold_turkey (2026-11-18)

- **Turkeys / creatures:** `"turkeys": [{"id", "at": [x, y, yaw] | actor, "walk": [["w4", x, y]], "speed",
  "pecks": ["w9"], "z", "trail": actor}]`. Verbs `turkey` (the person poofs into it) and `unturkey` (they pop back).
  `trail` glues the creature to an actor's path, which is how the hook's poof-mid-sprint works.
- **Spot shots:** `"on": {"x", "y", "yaw"}` frames a place or creature (an invisible stand-in). Spot shots are never
  "close".
- **Box props:** `"props": [{"pos", "size", "color"}]` (pizza box, mug, homework).
- **`loop` verb:** a repeated arm motion (sharpening, stirring).
- **Moving props hide per frame** whenever they would block the lens or the subject (`sets.MOVERS`), like extras.
- **Extras never wear a cast member's avatar.**
- **Saved sets now:** north_pole, dining_room (Thanksgiving table with the ham). The bedroom has a beanbag.

### Follower crowds (followers video, 2026-11-18)

`"followers": [{"leader": "jax", "n": 28, "cols": 4, "gap": 2.2, "back": 2.6, "row": 2.3, "gait": "walk"|"run",
"appear": "w13", "appear_step": 0.03, "leave": "w14", "leave_step": 0.07, "loop": "scrub", "loop_at": "w5"}]`.

- A block of extras stands behind the leader. They walk where he walks, pop in on a cue (`appear`), copy an action
  (`loop`), or turn around one by one and leave (`leave`).
- Keep n at 40 or fewer per beat (render time). A high wide shot sells "hundreds".
- Pigeons: a turkey with `"style": "pigeon", "scale": 0.35`.

### Translated versions (dubs)

1. Make `bounce/clips/<name>_<lang>/beats_<lang>.json`: a list with the translation of every plan.json beat, in the
   same order. Translate per beat. Keep it tight, because Spanish runs about 25 % longer when spoken.
2. Record the translated narration (same narrator) to `audio/vo_raw.mp3`, or let `make_video.py dub` make it.
3. Run `python bounce/tools/dub.py bounce/clips/<name> bounce/clips/<name>_<lang> --lang es --retime --target <s>`.
   This tightens pauses, applies a mild speed-up, times every word with faster-whisper, and re-stages the plan on
   the new words (every "wN" maps to the matching translated word).
4. Run `python make_video.py check` and then `final` on the new clip. Captions come out in the new language
   (Fredoka covers accents, and ¿ ¡ are stripped).

Without `--retime`, dub.py keeps the original frames and squeezes the dub into the original cuts. Only use that when
the translation runs within about 15 % of the original length.

### selfie_pound additions (2026-11-18)

- **No phasing (rule):** nothing may pop in or out mid-shot. Extras, occluding props and moving creatures that
  would block a shot are hidden for that WHOLE shot, so changes only happen on cuts (`fr["cut"]` in the bake,
  `sets.precompute_shot_hides`). Story-driven pop-ins (poofs, appear) still use a sparkle so they read as magic.
- **Line of sight:** every plan shot checks whether another cast member stands between the lens and the subject
  and rotates the angle (+-45, +-90, +-135 degrees) until it's clear. Facing pairs never show the back of a head.
- **Verbs:**
  - `sink` (`to` depth in studs, or `by`): heavy characters sink into the floor. A 4th value in `place` starts them
    already sunk.
  - `selfie` (arm up, flash, shutter; `sink` per snap).
  - `photo` (camera to the eye, flash; the `target` rises by `lift`).
- **Characters:** 26 in catalogue clothing. New this video: remy, tess, skye, rosa, milo, ivy, dex. Milo, ivy and dex
  also join the crowd pool. Reuse a few familiar faces per video, but give every new story its own leads.

### Hand props and belly (2026-11-18)

- `selfie` puts a phone in the right hand around the snap. `photo` does the same with a camera. Use
  `{"do": "hold", "item": "phone"|"camera", "at", "until"}` to keep one in hand for a whole beat.
  These come from the bake's `held` field and are built in blender_render.
- Belly: `sink` also sets a girth (sink depth / 2.6, so full at 2.6 studs), and the renderer widens a copy of the
  torso (same shirt texture) to match. It slims back down as the character rises. Limbs and head are untouched.

- **Holes (rule):** nobody may go into the floor invisibly. Anyone below floor level stands in a visible pit
  (a dark hole and cracked chunks around the rim). It follows them and grows with depth.

### Cooties kit: bugs, flying, new verbs, sets (2026-11-19)

Built for the "cooties" video; reusable for any creature or transformation premise.

- **Bug stages on a person** (rendered on their own body): `{"who": "lily", "do": "bug", "to": 1|2|3, "dur"}`.
  0-1: green spots climb from the left arm over the torso and legs to the head (over `dur`, default 0.9 s);
  2: antennae pop out; 3: buzzing wings. `{"do": "cure"}` clears everything at once (sparkle) and lands a flyer.
  Start a beat already infected with `"bugs": {"lily": 2}`.
- **Flying:** `{"do": "fly", "h": 5}` hovers at that height with a buzz bob; `{"do": "land"}`. Start a beat in
  the air with `"flying": {"fogg": 5}`. Pair with bug stage 3 for wings.
- **Bug creatures** (`render/creatures.py`), through the turkey system (`"turkeys": [...]` + `turkey`/`unturkey`
  verbs to poof a person into one and back): styles `beetle` (`"beetle:#ef4444"` = wearing a cap in that colour),
  `ladybug` (`"ladybug:sash"` = the mayor), `firefly` (glowing tail, flapping wings; use `"z"` or `"hover"`),
  `cootie` (small bug; scale 0.3-0.5 for swarms), `queen` (the Cootie Queen, scale 3.5-4.5). Extra keys:
  `"z_keys": [["w3", -14], ["w5", 0]]` (rise out of the ground / dive), `"scale_keys": [["w9", 1], ["w11", 0.2]]`
  (shrink / grow), `"hover": 0.3` (bob). Wings flap automatically.
- **New verbs:** `hug` (`"to"`), `high_five` (`"to"`, slap + sparkle), `draw` (`"on"` a person, marker in hand,
  small circles; pair with `cure` on the target), `scoop` (`"target"`: lifts a person into his arms).
- **New props:** marker, pool_noodle, oven_mitt, mailbag (hand); microphone, soccer_ball, cereal_bowl, wedding_arch,
  rocking_chair, shelf_photo, sandbox, slide, jungle_gym, exam_bed, medical_cabinet (placed).
- **New sets:** `playground` (night by default; sandbox at (0, -10) right behind the stage, slide, jungle gym,
  swings, fence, lamps; `"look": "day"` for daytime) and `doctor_office` (exam bed, cabinet, eye and height charts).
- **New cast:** grandma, doctor, fogg (Mr. Fogg the mailman).
- **Checks:** `picture_words.json` knows spots, antennae, wings, beetle, ladybug, firefly, bug/cooties, queen,
  marker, draw, high-five, fly, sandbox, doctor, wedding, noodles, mitts, tv, announcements, soccer, breakfast.
- **Tests:** `python bounce/run.py bounce/scenes/bugtest.py --fps 24 --sheet-only` (stages + every bug);
  `ONLY=marker,sandbox python bounce/run.py bounce/scenes/proptest.py --fps 24 --sheet-only` (any props).

### Maze kit: maze sets, the Gatekeeper, moving walls (2026-11-20)

Built for "the maze". Shared pieces live in `render/maze_kit.py` (36-stud block-stone
walls with ivy, a real random grid maze, lanterns, moon fills, houses, the tiny door wall).
- **Sets** (all saved in `render/setlib/`):
  - `maze_gate`: the town plaza at the great gate. Start line at y -6. Looks day, `dusk`, night.
  - `maze_hall`: a long hall along y, 20 wide, with corners at left y -36..-24 and right y 20..32. Night by default.
    The side walls are cutaways.
  - `maze_deadend`: the hall stops at the outer wall, which holds the tiny door and a NO RUNNING plaque.
  - `maze_exit`: outside the wall at sunrise (dusk look), with a pizza shop. Its open window at x 11..17 shows a
    person standing at (14, -3.6).
  - `maze_aerial`: the town ringed by the maze.
  - `map_room`: desk (`"on": "desk"`), seat `chair`, map stacks.
- **New look** `dusk`: an orange-pink sky and a low warm sun (LOOKS in sets.py). Any look can now set `sky` and
  `clouds` colour stops.
- **The Gatekeeper**: creature style `gatekeeper[:reach|:wide][:red]` in a beat's `turkeys`.
  - Use scale 3.2, which makes it about 23 studs tall and fits a 20-wide hall. At scale 4 its arms vanish into the
    walls.
  - To change pose or eye colour, swap variants with show/hide.
  - `walk` moves it; `pecks` makes it lean down (the sniff).
  - Frame it with spot shots (`"on": {"x", "y"}`) or on the kid with the giant behind. Never use `wide` on the
    giant box from the side: the camera ends up inside a wall.
- **Props**:
  - `maze_door`: a gate leaf. It slides from x ±10.6 to ±3.7 at y -15.5.
  - `maze_slab`: a moving wall segment.
  - `door_leaf`: hinged at its x 0 edge. Swing it with a path yaw of -100.
  - The rest: `statue_broken`, `puddle`, `fallen_slab`, `map_paper` (hand), `map_stack`, `map_pile`,
    `pizza_box_open` (hand), `finish_ribbon`.
  - Every prop takes a `path` of `[t, x, y, yaw, z, pitch]`. Use it for throws, slides and swings.
- **Verb** `rock_race`: `{"to": [x, y], "dur": 3}`. The person sits in a rocking chair that rocks itself along.
- **Aerial**: add a beat `"frames": [{"name": "maze_ring", "pos": [0, 0, 0], "size": [470, 470, 36]}]`. It is an
  invisible framing box. Shoot it with `{"on": "prop:maze_ring", "size": "wide", "height": "top"}`.
- **Cast**: `gary` (long grey beard) and `pizza_guy` (red cap, beard).
- **Test**: `python bounce/run.py bounce/scenes/gktest.py ...` renders the Gatekeeper.

### Golf kit (birdie_town)

- Sets `golf_green` (cup at (4, -1), bunker centre (-7, -15)), `golf_tee` (HOLE 3 / PAR 3 sign at (7, -7), big tree at (-20, -7)),
  `golf_club` (plaza in front of the clubhouse). Code: `render/golf_kit.py`.
- Props `golf_ball` (origin = its centre, radius 0.36), `golf_tee_peg`, `golf_cart`, `golf_flag`, `frog`, `sand_pile`; hand items
  `golf_club`, `golf_putter`, `golf_rake`, `scorecard`.
- Creatures `bird:<body>:<cap>[:stache]`, `eagle`, `bogeyman[:reach|:up|:down][:mad]` (scale 1.2-1.6).
- Verb `golf_swing`: `at` = the hit; `putt`, `miss`, `from`, `until`, `face`. The ball sits 2.3 studs in front and flies to the golfer's left.
- Beat `"fx": [["impact"|"dust"|"sparkle"|"confetti", "w3", x, y, z]]`; plan `"extras": [avatar, ...]` picks the background people.
- `tools/painted_cast.py`: golf clothes and hats painted onto the bundled bodies (no Roblox account needed).
- Whole example with a script that writes the plan: `examples/birdie_town/`.

### Stills: look at every shot in a minute

`python bounce/tools/stills.py bounce/clips/<name> [--segs 3,7]` draws two stills per shot onto `stills/sheet_N.jpg`. Do this before a preview.

### No graphics card

`run.py` switches to a processor mode by itself on computers without one (`cpu_mode()` in `render/blender_render.py`).

## 4. Render

```
python bounce/tools/story_render.py bounce/clips/<name> --res 540x960 --samples 8 --jobs 4         # preview
python bounce/tools/story_render.py bounce/clips/<name> --res 1080x1920 --samples 32 --quality final --jobs 3
python bounce/tools/story_render.py bounce/clips/<name> --only-post        # re-grade / re-caption / re-mix only
```

Steps, in order:

1. Render the segments in parallel.
2. Join them.
3. Apply the vivid grade.
4. Generate foley and ambience.
5. Add one-word captions.
6. Mix: voice, music (`MUSIC_DB`), effects, ambience; -14 LUFS.
7. Write `out.mp4` and contact sheets.

The raw segment frames stay in `segs/` without grading or captions, so the look and the captions can change without
re-rendering.

## 5. Check before delivering

**The picture shows what the line says (rule 2026-11-19).** Every object, place and action a line names is on
screen in that line's shots, used the way the line says: the controller is in his hand, he is on the swing, the bike
goes down the stairs. A stand-in (a coloured box, the wrong place, a generic fall, someone standing with arms out)
does not count. Crowd sizes are the exception: "three thousand" only needs to look like a lot. Background:
the review of earlier videos.

`python make_video.py check <name>` now enforces it, together with the camera and collision problems from that review:

| tag | what it means | fix |
|---|---|---|
| PICTURE | the line names a word from `core/picture_words.json` and the beat stages none of its evidence | stage it (set, named prop, `hold` item, verb, face, creature); if it can't be built, rewrite the line BEFORE voicing. A beat may waive a word with `"not_shown": {"word": "why"}` (e.g. "the remote went missing"); every waiver is printed for the user |
| BACK | the subject's face is turned more than 80 deg from the lens | turn the subject toward the camera or move the camera (`waz` in front of the face) |
| BLOCK | a cast member or a box prop is between the lens and a subject | move the camera or the blocker |
| INSIDE | the camera is inside a body or prop | move the camera |
| EDGE / TINY | head out of frame or at the edge / subject under 12 % of the frame height | tighter size, recentre |
| CLIP | extras, crowd members or creatures pass through someone | spread the crowd (`gap`, `row`), move the creature |

Name props in `plan.json` (`"name": "lamp"`) so the check can see them; a named plain box is reported as a
placeholder. `preview` also runs `tools/frame_qc.py`, which flags frames that are almost one flat colour (the camera
inside a wall or counter). Then:

- Look at the contact sheets (`sheet_*.jpg`). Check that every shot shows the place the line names, that extras
  never block the hero, that no camera sits inside a wall or prop, and that the bus and other moving props read.
- Check `sfx.json` and `amb.json` exist. Run `ffprobe` on `out.mp4` and confirm 1080x1920, 24 fps, the right
  duration and an audio stream.
- You cannot hear the audio: say so, and list what was placed.

## 6. Assets added for this pipeline

| path | what |
|---|---|
| `assets/sfx/` | 141 sounds: CC0 Kenney packs and BigSoundBank. See `LICENSES.md`; rebuild with `tools/build_sfx_lib.py`. |
| `assets/fonts/Fredoka-var.ttf` | Caption font (OFL, Google Fonts). |
| `bounce/clips/<name>/audio/music.(wav|mp3)` | Optional. Your own instrumental. Without one, a soft synth bed is made automatically. |

## 7. Translated versions (dubs)

A dub reuses the finished clip's staging and its music (never regenerate the music). Make `bounce/clips/<name>_es/`
with `beats_es.json`: `{"source": "<name>", "lang": "es", "signs": {"3 DAYS": "3 DÍAS"}, "beats": [one translated line
per source beat]}`. Put the same narrator's translated voice at `audio/vo_raw.mp3` (or pick a voice that speaks that language in
settings.json, e.g. edge `es-MX-JorgeNeural`; dubs also need `pip install faster-whisper`), then:

    python make_video.py dub <name>_es      # tidy voice, align words (faster-whisper), stretch the staging per beat
    python make_video.py check <name>_es    # stretched beats can break the 3 s shot limit or end a hug early: fix in
    python make_video.py final <name>_es    # <name>_es/plan.json (a copy; the source stays as it was)

Captions come from `captions.json` (the spoken language); `timings.json` keeps the source words so every `wN` still
lands in its beat. Spanish runs ~15 % longer than English: expect the 1.25x speed cap.

**Golf Town, episodes 2 and 3** (`bounce/render/golf_kit.py`): sets `golf_tee4` (hole 4, par 4, pond), `golf_19` (minigolf hole
with a grumpy windmill; add the prop `windmill_sails` with yaw 90 and spin its path's pitch), `chip_roof`. Creatures `albatross[:#visor]`,
`doublebogey[:down|:reach|:up][:mad][:boss|:goofy][:bonk][:ko]`, `triplebogey[:down|:reach|:up|:hug|:swing|:swung][:mad][:first|:second|:third][:cry][:sit][:nobag]`.
Props `fish`, `big_pencil`, `bus`, `splash`, `handbag`, `handbag_open`, `bucket_sand`, `big_nest`, `big_egg`, `big_egg_cracked`, `sandwich`,
`mayor_hat`, `golf_club_wrong`. `bounce/tools/plan_writer.py` helps to write a plan.json from the voice's word times: see
`examples/albatross/make_plan.py` and `examples/nineteen/make_plan.py`.

**Golf Town, episode 4** (`examples/fore/make_plan.py`): set `golf_sky` (above the clouds, no floor). Creatures `duck[:#cap][:teal][:triple]`
(`:triple` = the Triple Bogey as a duck), `chick[:open][:shell][:mad][:full][:nowing]` (scale it from 1 to giant), `condor`. Props `cloud`,
`chick_wing` (a wing to stand on), `big_shadow`, `egg_shell`, `ball_pile`, `shoe`. Sounds `quack_0..2`. A box in a tall frame is limited by
its WIDTH: `make_plan.py` shrinks a shot's `size` so the whole box fits.

**Golf Town, episode 5** (`examples/finale/make_plan.py`): sets `golf_18` (hole 18, par 5, with the nest mountain far away), `golf_peak`
(the mountain top; add `big_nest` as a prop) and `town_lot` (a street with an empty lawn at (0, -12) where a building can land or be taken).
Creature `condor[:open][:cry][:nice][:hug][:kid]` (`:kid` = Chip as a condor). Props `school_mini`, `pizza_shop`, `mulligan` (a card, can be
held), `mohawk`, `feather_arms`, `big_wings`, `nose_beak`. `add_turkeys` creatures take `flap` (wing beats a second). Something a creature
carries follows the creature's `z_keys` ease: see `lifted()`.

**Mini Golf Town** (`bounce/render/mini_kit.py`; pictures: `PART=people|croc|nine|mouth|town|props|shrink python bounce/run.py
bounce/scenes/minitest.py --fps 24 --sheet-only --out <folder>`, ~10 s each): sets `mini_nine` (hole nine: put the creature `croc` at
[0, -16, 0], scale 1.3; a putt with yaw 90 rolls toward it), `croc_mouth` (inside him: way out at y -26, hole at (0, 20); prop
`mouth_teeth` at (0, -27.5), z 11 = half open, slide it down to z 5 to shut) and `tiny_town` (look `cavern`). Creature
`croc[:shut|:half|:open|:wide][:laugh|:sneeze|:mad|:tickle][:notooth][:notongue]`. Props `lunchbox` (somebody of size ~0.35 stands inside),
`cupcake`, `croc_tooth`, `mouth_teeth`. **People sizes:** `"sizes": {"ollie": 0.72}` in the plan (every beat) or in one beat; verbs `shrink` /
`grow` with `"to": size` change it with a pop, sparkle and boing. Inside `croc_mouth` and `tiny_town` everybody is size 1: the world is big. Plan extras from episode 1 (`examples/mini1/make_plan.py`):
a prop with `"wear": "ollie", "from": "w5", "z": 0.85, "waddle": true` goes where he goes (the tooth costume); a creature takes `x_keys`
(slides sideways); `hop` / `jump` take `"face"` (without it they grin); an `fx` takes a size as its last value; `flying: {who: h}` lifts somebody.
`bounce/tools/join_opening.py <opening> <story> <out>` puts a separately staged opening in front of a finished story, to test two openings.
With `--skip N` it leaves out the story's beat N, so a finished video gets a new first line without drawing it all again (`examples/football_openings/make_plan.py`).

**Football** (`bounce/render/football_kit.py`; pictures: `PART=pitch|empty|garden|lost|white|props python bounce/run.py bounce/scenes/footballtest.py`):
sets `foot_pitch` (goal, crowd, the clock that never stops; seats `bench1` to `bench3`), `foot_empty` (the same at dusk, empty), `foot_garden` (the Referee fits
behind the hedge at (6.4, -9.3)), `foot_lost` (the lost stadium), `foot_white`. Creature `cat[:mad|:sing|:happy]`. To hold up: `red_card`, `yellow_card`,
`gold_whistle`. Props `football` (centre at its middle, so it can spin), `giant_red_card`, `giant_yellow_card`, `red_puff` (somebody vanishes), `nan_scarf`, `ref_hat`,
`music_note`, `shout_ring`, `cobweb`, `fans`, `fans2`. Sounds `ref_whistle`, `crowd_sing`. People: `tools/football_cast.py`. The helpers `card`, `gone`, `fball`, `fans`
and `sway` in `examples/sent_off/make_plan.py` do the red card, the vanishing, the ball and the singing crowd: copy them for episode 2.
Whoever holds up a card must stand at yaw 0 or be turned towards screen-right, or the card is seen from its thin side.
Also set `foot_gate` (the lost stadium with the golden gate home). The staging helpers for episodes 2 to 5 live in `bounce/tools/football_staging.py`: `card`, `puff`,
`gone`, `become` (one person turns into another), `swallow` (the ground opens), `fly`, `gate`, `rings`, `kick_ball`, `ending`, `finish`.
**A creature must never walk at the camera:** the engine hides creatures between the camera and the middle of the shot, and `check` does not notice.
Let it walk sideways, and look at a still of every creature beat.

**Mini Golf Town, episodes 2 to 5** (`bounce/render/mini_kit2.py`; pictures: `PART=ant|sand|green|gold|props|window python
bounce/run.py bounce/scenes/minitest2.py --fps 24 --sheet-only --out <folder>`): sets `bunker_desert` (quicksand desert) and
`king_green` (King Putt's hole: cup at (0, -9), throne, castle; the castle wall is at y -31, climb it with yaw 180 + pitch 90).
Creature `ant[:open][:mad][:happy][:watch][:leg]` (as big as a horse; its legs walk; `"legs_on": true`, `"leg_rate"`, `"pitch": 90` = climbing).
Props `ball_mom`, `ball_note`, `cupcake_flat`, `lunchbox_flat`, `ruler`, `tee_board`, `sand_swirl`, `big_crown`, `pencil_legs`,
`pencil_leg`, `wig`, `chef_hat`, `big_cookie`, `matchbox_bed`, `dad_watch`, `night_window`. Characters `dad_gold`, `mom_gold`, `ruby_gold`,
`king_red`, `king_tiny` (size 0.5), `baker_bald` (`tools/gold_cast.py`). Verb `glide` (carried along: riding, surfing). Beat option
`"no_pit": true`: a sunk body just disappears in the sand. A 4th `place` number is depth: 2 = in the sand to the waist, -3 = up in the air.
**Staging helpers for this series: `bounce/tools/mini_stage.py`** (`rain` giant balls, `swap`, `snap`, `ant`, `stuck`, `dance`, `put`; `finish`
turns two people towards each other). Turning: yaw > 0 = towards screen right (-x), so somebody at +x faces the middle with yaw > 0.

## How long it takes (cloud computer, 4 processors, no graphics card)

Measured on 30 Dec 2026. A 50 s video is 1,200 pictures, and each is drawn from nothing: old parts save building time, not
drawing time. One full-size picture took 7.3 s: about 5 s working out light and shadow, 1 s cleaning up speckles, 1 s packing the file.
- `final` now draws at 810x1440 and enlarges to 1080x1920 before the captions go on (`run.py --draw 0.75`): about twice as fast (same
  scene, back to back: outdoors 7.1 -> 3.6 s a picture, Tiny Town 9.6 -> 5.3 s), and no difference to see side by side. `TSE_DRAW=1` turns it off. With a graphics card it is off.
- Pictures are packed loosely (Blender `compression = 5`). Captions run on all processors.
- Scenes whose pictures would be the same are kept (`segs/<n>/key.txt`). `TSE_REDO=1` draws them anyway.
- One opening per video, inside the plan. Two openings cost an extra 20 minutes and a second finishing run.
- More jobs do not help: 3 is as fast as 4.
- So a 50 s video takes about 75 to 110 minutes to draw, plus the finishing. Each cloud session has its own computer: two sessions
  draw two videos at the same time.
- Tried, no use: fewer light samples (2 instead of 3 saved nothing), no bounces.

## Disk space

One finished episode leaves about 7 GB of drawn pictures in `bounce/clips/<name>/` (`segs/` about 4-5 GB, `frames/` about 3 GB).
Once its video is in `finished_videos/` and pushed, delete `frames/`; delete `segs/` too for episodes that won't change again.
Have 10 GB free (`df -h .`) before a `final`. A full disk cuts pictures short: remove PNGs without an ending before retrying.

## Basketball parts ("Travelling" season)

- **Sets:** `hoop_town` (court, hoop with the rim at (0, -13.4), houses; looks day, `dusk`, night) and `moon`.
- **Props:** `render/hoops_kit.py` (balls, giant clock, footprint, giant legs) and `render/hoops_kit2.py` (ball mountain, clocks showing
  2000, 0200, 00:10, 0:24, 0:10, 0:05 to 0:01, donut, old sock, mailbox and car with squashed versions, `big_moon`).
- **Staging helpers:** `tools/hoops_stage.py` (bounce, held, stride, poof) and `tools/hoops_stage2.py`: `giant` (Stretch), `ride` (a kid on
  Dad's shoulders), `fly` (a prop along points), `ball_drop`, `roller` (a giant ball rolls), `floaters` (people drift up), `moon_up`.
- **Examples:** `examples/travel1` to `travel5`.

## Swimming parts ("Sink or Swim" series)

- **Sets:** `swim_pool` (day), `swim_moon` (night), `swim_hut` (the lifeguard's hut, shelves of jars), `swim_bottom` (the empty deep end),
  `swim_deep` (under water). `pooldark` is the spooky look for the empty pool.
- **Props:** `render/swim_kit.py`: jars with people inside, butterfly wings, `milo_dog` and other dogs, a crocodile with four mouths, `whirl`,
  `big_wave`, `flood_water`, `town_water`, `foam`, `bubbles`, `rain_curtain`, floats, the old sign (three versions), `fish_bowl`, `jax_fish`.
- **Staging helpers:** `tools/swim_staging.py`: `swim` (a person swims a stroke), `splash`, `foam`, `winged` (wings grow on somebody), `flyer`,
  `dog`, `arc` (a prop jumps), `mover`, `poof`, `sizes` (a different size in one beat). Strokes: `tools/swim_poses.py`.
- **Watch out:** an actor's yaw +90 faces the left of the screen, but a dog or crocodile prop is the other way round. Keep splashes behind people.
- **Examples:** `examples/swim1` to `swim5`.

## Boxing parts ("Out Cold" season)

- **Sets:** `box_ring` (the ring in the middle of town, open toward the camera, crowd and houses behind) and `box_kitchen` (put the freezer at about (3.4, -5.6)).
- **Props** (`render/box_kit.py`): `ice_block`, `ice_tall`, `ice_long`, `ice_shards`, `big_bell`, `bell_loose`, `bell_frame`, `ring_lamp`, `ring_lamp_on`, `pull_rope`, `towel`,
  `banana`, `shadow_hand` (somebody can stand on it), `shadow_finger`, `long_lace`, `tangle`, `bow`, `clock_4`, `clock_5`, `tiny_steps`, `freezer_open`, `freezer_shut`, and flat people:
  `flat_<name>` (path pitch -90 stands them up) and `shade_<name>` (the same in black).
- **Characters** (`tools/box_cast.py`): Milo with the yellow lace (`milo_lace`, `milo_box` with gloves), `jax_box`, and living shadows `*_shadow` of ten people.
- **Staging helpers:** `tools/box_stage.py`: `freeze`, `crack`, `bell`, `count`, `down` (sits on the floor: the face stays visible), `flatten`, `waves`, `knock`, `flick`, `big` (the giant
  shadow; the verbs `grow` and `shrink` change its size), and the looks `DARK`, `BLACKOUT` and `LAMP`.
- `"look"` of a beat can be a dictionary of single settings (sun height, brightness), not only a name.
- White dust balls near the camera look like snowballs: put the dust behind the feet and keep it at size 0.6 or less. Somebody flat on the ground needs a `high` shot.
- **Examples:** `examples/boxing1` to `boxing5`.

## True stories parts ("And this really happened")

- **Set:** `race_road` (`render/true_kit.py`): a long country road along y; the runners come toward the camera. Potato field at screen left, houses and hills far away.
- **The hungry bed:** `bed_low` + `bed_lid` (the quilt with teeth) + `bed_eyes`, `bed_eyes_shock` or `bed_eyes_sleep`. Always place it with `bed(...)` from `tools/true_stage.py`: it can
  drive, open, chew, tremble and breathe. `legs` = two legs stick out (`leg_red`, `leg_farm`, `leg_purple`, `leg_orange`), `spit` = it fires somebody out, `chomp`, `snore`.
- **Props:** `alarm_clock`, `night_table`, `straw_hat`, `potato`, `potato_sack`, `money_bag`, `race_start`, `race_finish`, `tape`, `zzz`, and `true_board` (the reveal: name and year. For the
  next story make another board with its own words).
- **Characters** (`tools/true_cast.py`): `champ` (red, number 1, golden headband) and `farmer` (straw hat, big white moustache). Made up on purpose: never copy a real face.
- **Sounds** (`tools/make_true_sfx.py`): `snore`, `alarm_clock`.
- **Staging helpers:** `go` (runs toward us), `shuffle`, `ringing`, `confetti`, `fans`. Both arms up: a negative `arms.raise`, or the arms cover the face.
- Every story keeps its facts and sources in `scripts/true-stories/<name>-facts.md`.
- **Example:** `examples/true1`.

## Plain true stories (no magic; the owner's wish of 31 Dec 2026)

- Tell somebody's story in a normal way: name them early, say "this is a true story" near the start, show only what happened. Still opens on "In this town" and ends on a question.
- **Sets** (`render/true_kit2.py`): `true_olympic` (a huge indoor pool: near deck at y 0, blocks at y -105.6 and z 2.2, lane middles x 0, 6, 12) and `true_hotel` (a little pool under palm trees).
- **Props:** `africa_map` + `map_pin`, `swim_trunks`, `swim_goggles`, `run_shoes`, `time_board`, `then_now`, `eric_board` (write a new board for a new name with `_board`).
- **Characters** (`tools/true_cast2.py`): `eric`, `eric_shorts`, `eric_coach`, `lane_red`, `lane_blue`, `pool_coach`, `team_1` to `team_3`, `bare_runner`.
- **Staging helpers** (`tools/true_stage2.py`): `B` adds water, roof and sign (`roof=False`, or `roof=5` = gone from word 5, for a view from high up), `swim`, `on_block`, `dive`, `cheer`, `drop_pin`.
- A pose at the start of a scene: `finish` marks it `"now": true`, so nobody stands up first and then snaps into it. Any plan can use `"now": true` on a `pose`.
- Dark brown skin: use #8D5A3B or lighter, or the face gets hard to read on a phone.
- **Example:** `examples/true2`.

## Leicester parts (true story "The Shrinking Team")

Plan: `examples/leicester/make_plan.py`. Kit: `render/leicester_kit.py`. People: `tools/leicester_cast.py`.
- Sets: `lei_pitch` (the football pitch without the broken clock), `lei_snow` (the same at Christmas), `lei_lounge` (living room at night: `sit` on `sofa1`-`sofa3`, `back1`/`back2` = the top of the sofa; a `tv_*` goes at (-9.6, -0.6) yaw -60, camera az -60), `lei_rink` (ice rink, finish line at x -9).
- Things: `giant_leg` (giant's boot and leg), `team_shoe`, `league_low` / `league_top`, `odds_board`, `reveal_board` (both have long legs: put them at z 3 so people fit in front), `big_pizza` (pitch -70 shows its top), `xmas_tree`, `snowfall`, `trophy`, `gold_medal`, `tv_00` / `tv_20` / `tv_21` / `tv_22` / `tv_end`, `team_house` + `team_house_roof` (roof at z 7.4).
- People: `pia` (5) and `bo` (3) join `benny`, `danny`, `tansy` in the purple team; `skate_last`, `skate_1` to `skate_4`.
- Use `bump()` in the plan (up and down with `sink`) instead of `hop` when the camera is close: a hop's dust balls look like snow.

## One Dart parts (true story of the youngest darts world champion)

Plan: `examples/littler/make_plan.py`. Kit: `render/littler_kit.py`. People: `tools/littler_cast.py`.
- Set: `dart_hall` (thousands of fans, use it with its own look). Home scenes use `lei_lounge`, the shops `town_lot`, the tease `tennis_court`.
- Boards: `dart_wall` (the big stage), `home_board`, `toy_stand` (at home), `toy_board` (from the shop). In the plan: `spot(20, "treble")` gives a place on a board, `throw(b, WALL, t, spot(...))` makes a dart hit it at time t, `stuck(...)` leaves one in, `close(...)` films it straight on. `stop=0.9` is slow motion: the dart never arrives.
- Things: `dart`, `dart_held` (hand), `score_00` to `score_73`, `dart_arch` (the walk-on), `flames`, `fans_180`, `school_banner`, `pound_shop`, `kebab_shop`, `kebab` (hand), `luke_board` (the reveal, z 3.4), `home_suitcase`, `home_ticket`.
- People: `luke` (16 and 17), `luke_six`, `luke_baby` (make them small with `size`), `dart_rival`, `dart_vet`, `dart_pro`, `racket_girl`.
- A frame that starts below the floor (negative z) must not be filmed from `"ground"` in a room: the camera then jumps to the side.
- The last colour step (`tools/grade.py`) turns warm brown hair ginger: give brown hair a muted tint (like `#5f4a3b`) and check it on a graded picture.
- The spoken word sits at about 60% of the height: keep faces above 52% or below 64%.
- Repainted somebody? Finished scenes are only redrawn when their staging changes: put `TSE_REDO=1` in front of the final.

## Golf 1913 parts (true story "The Boy Who Carried the Bags")

- **Characters** (`tools/ouimet_cast.py`): `harry` and `ted` (champions: play them at size 3.4, eighteen studs high), `francis`, `eddie` (the small caddie: size 0.52). Made-up faces, no badges.
- **Props** (`render/bag_kit.py`): `golf_bag`, `bag_back` (worn: it hangs behind somebody), `leg_harry` and `leg_ted` (giant legs with golf shoes), `rule_board`, `low_board`, `score_board`
  (the numbers are signs at x -2.6), `gold_cup`, `silver_cup`, `calendar_june`, `calendar_sept`, `green_slab` (a piece of golf course).
- **Staging helpers:** `tools/ouimet_stage.py`: `slam` (something heavy drops out of the sky), `pop`, `bag`, `cycle`, and `CLAP`, `STOP`, `GRAB`.
- A normal person in front of two giants stands well back (y about -3 to -7), or the camera cuts the feet off.
- **Facts first:** `scripts/true-stories/<name>-facts.md` lists every fact with two sources, and what was left out. **Example:** `examples/ouimet`.
- `"puff": 0` on a `hop` or `jump` leaves out the dust balls (close-ups). The spoken words sit at 0.6 of the picture height: keep signs above that.

## Tennis parts seen from the side (true story "The Flight Home")

Everybody is normal size here and there is no magic. The camera sees the court from the side (net at x 0, players at x 4 and x -4), so both faces show.

- **Characters** (`tools/flight_cast.py`): `emma` (red shirt, white visor), `emma_cut` (small scraped knee), `emma_band` (bandaged knee), `emma_exam` (school blazer), `medal_ace` (Olympic gold medal), `rival` (navy and orange).
- **Sets** (`render/flight_kit.py`): `big_court` (full stadium, umpire's seat `chair`), `outer_court` (small court, trees, city), `city_square` (pavement and city), `exam_hall` (seats `desk`, `desk_l`, `desk_r`, `back_l`, `back_m`, `back_r`; put `exam_desk` at (0, 0.9)), `change_room` (lockers, seat `bench`).
- **Props:** `suitcase`, `flight_ticket`, `big_plane`, `entry_gate` + `gate_door` + `tick`, `earphones`, `ear_case`, `kit_bag`, `towel`, `court_bench`, `rule_screen`, `score_53`, `score_63`, `sets_screen` (its numbers are signs at x -3.3).
- **Already in a pose in the first picture:** `do(who, "pose", -0.6, pose=..., keep=True, early=True)`. Poses with bent legs lower the body by themselves: do not add `sink`.
- **Spoken words off the faces:** `words_at` in a beat moves them (0 top, 1 bottom; `[[0, 0.75], [1.2, 0.86]]` = from that second). Without it they stay at 0.61. Changing it needs only `story_render.py <clip> ... --only-post`, no new drawing.
- **Example:** `examples/raducanu`. Test pictures: `bounce/scenes/flighttest.py`.

## Football parts for a big final (true story "The Napkin")

Normal sizes and no magic. The boy is an ordinary character at `"sizes": {"kid": 0.66}`.

- **Characters** (`tools/napkin_cast.py`): `tiny_kid` (blue 7), `tiny_day` (everyday clothes), `ten_club` (blue and red stripes), `ten_sky`, `sky_9`, `sky_11` (sky blue and white stripes), `final_yel`, `final_wht`, `final_red`, `final_navy`, `kid_orange`, `boss_nap` (navy blazer), `doc_coat` (white coat).
- **Sets** (`render/napkin_kit.py`): `cup_stadium` (big stadium without goals: add `goal_net`), `trial_ground` (the club house), `cafe` (seat `chair`, put `cafe_table` at (0, 0.5)), `ocean` (for `big_plane`), `auction_room`.
- **Props:** `napkin_blank`, `napkin_deal`, `napkin_signed`, `napkin_frame`, `big_pen`, `med_bottle`, `height_chart`, `stop_watch`, `cafe_table`, `gold_ball`, `world_cup`, `rule_small`, `score_3_3`, `score_1_0`, `score_3_2`, `calendar_oct`, `calendar_nov`, `calendar_dec`, `gavel`.
- **Staging helpers** for true stories (`tools/real_stage.py`): `put`, `early` (already in a pose), `cycle`, `cheer`, `bounce`, `pop`, `still`, `only` (swap people), `soccer`, `dribble`, `tackle`, `kick`, `words_at`.
- **Example:** `examples/napkin` (`side` = a shot at goal from the side, `spot` = seen from inside the goal). Test pictures: `PART=cup bounce/scenes/napkintest.py`.
