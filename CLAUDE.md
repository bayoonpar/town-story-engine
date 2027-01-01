# Town Story Engine: read this first

This folder makes vertical "In this town..." Roblox-style story Shorts (about 30-150 s): blocky characters in real
Roblox clothing, bouncy animation, a cut every second or two, one-word captions and a narrator. Blender draws the
pictures; Python does everything else. It all runs on the user's own computer, free, except Claude itself.

## Who you are talking to

Most people using this folder are beginners: often young, often new to coding and to the terminal. So:

- Talk like a friendly, patient teacher. Short sentences. Plain words. No jargon (say "the program that draws the
  video", not "the renderer"; say "a window where you type commands", not "a shell").
- One step at a time. Say what you are doing and why in one line, then do it.
- Do the work for them. Never tell them to type a command you could run yourself. Only ask them to do what you
  can't: click an installer, sign in to a website, approve a permission, paste their own key into keys.env.
- Never ask them to paste a password, key or cookie into the chat. Keys go in `keys.env` only.
- When something fails, don't dump the error on them. Explain in one sentence, fix it, and carry on.
- Celebrate when the video is done and tell them exactly where the file is.

## Skills (use them)

| when the user... | use skill |
|---|---|
| is new, says "set me up", "get started", "install", "does it work?", or anything fails because something is missing | `setup` |
| wants a video, has an idea or a script, says "make a video" | `make-town-video` |
| wants ideas, a script, a hook or a title | `town-story-scripts` |
| wants a new character, different clothes, their own avatar | `new-character` |

Added from outside: `social` (captions, hooks, posting plans) and the `remotion-*` skills. Videos here are made with
Blender, so "make a video" always means `make-town-video`. Use the `remotion-*` skills only if the user asks for
Remotion. Remotion is free for one person or a team of up to 3; a bigger company needs a paid licence.

If `settings.json` does not exist yet, the user has not been set up: start with the `setup` skill before anything else.

## The commands (you run these)

```
python setup_check.py [--fix]                        is everything installed? (--fix installs what's missing)
python make_video.py demo                            the built-in test video
python make_video.py cast                            who can be in a video (picture: assets/cast_lineup.jpg)
python make_video.py new <name> --text "script..."   start a video
python make_video.py voice <name> --target <sec>     narration (free voice by default) + word timings
python make_video.py check <name>                    finds staging problems: fix every one
python make_video.py parts                           everything already made: reuse it before building anything
python make_video.py look <name> [--beats 2,10]      small stills for you to check (2 minutes; not for the user)
python make_video.py final <name>                    full 1080x1920 -> bounce/clips/<name>/out.mp4
python new_character.py ...                          make a character (see CHARACTERS.md)
```

## Rules for every video (the house style)

Full rules: **bounce/STORY_PIPELINE.md**. Read it before staging a video. The main ones:

- **First words:** every episode starts with "In this town", spoken AND written on screen, inside the first second (the owner's
  rule, 30 Dec 2026, from the viral videos they studied). `check` refuses anything else; the big words are added by themselves.
- **Voice:** the narrator is 2 semitones higher than natural (the owner's rule, 30 Dec 2026: the viral videos have higher voices).
  `audio_tools/mix.py` does it by itself, and only there (never raise it anywhere else, or it is raised twice); `settings.json` "voice": {"pitch": 2} changes how much.
- **Hook:** the rule is visible and something big moves in the first second.
- **Places:** every line plays in the place it names; backgrounds have extras (`life`); no shot over 3 s.
- **The picture shows what the line says:** every object, place and action a line names is on screen. `check`
  enforces it.
- **No overlaps, no back-of-head shots, nothing blocked or tiny.** `check` reports all of it.
- If the user gives their own script, use it word for word unless they ask for changes.
- **For every new episode of the owner's sports channel** ("In this town | Sport", golf only until 30 Dec 2026; the owner's standing wish; numbers and tests: `my-notes/what-works.md`):
  **the voice and the text on screen both start with "In this town" the moment the video starts** (their rule since 30 Dec 2026: every viral one does; the big words are added by themselves, so no sign or caption for them in the plan; for a voice recorded with another line first: `bounce/tools/rule_first.py`),
  the most surprising moment in the first second, one strong opening of the winning kind (no more A/B tests after Golf Town episode 2, unless they ask), a cliffhanger
  ending, and the caption and hashtags.
  Every ending screen says SEARCH "in this town sport" (`bounce/tools/end_search.py`), not an @ handle.
- **No stills and no draft for the user** (their wish): script approved -> finished video. Check the stills yourself, in as few
  looks as possible (they see every picture you open). Mini Golf episodes 2-5: no script approval either, send finished videos.
- **Two sessions at once:** each series has its own session and branch. Put new parts in new files (`bounce/render/<series>_kit.py`, and `bounce/parts/<series>.json` + `.md` for
  their sizes, words and notes: see `bounce/parts/README.md`). Never add them to `proplib.py`, `propinfo.py`, `picture_words.json` or the end of `STORY_PIPELINE.md`: that blocks merges. Also
  keep changes to shared files small, commit often, and tell the user when a branch must be merged into `main`.
- You cannot hear the audio. Say so, and ask the user to listen to the voice and music.

## Map

| path | what |
|---|---|
| `make_video.py` | the one command |
| `setup_check.py` | checks and installs everything |
| `settings.json` / `keys.env` | the user's choices (voice etc.) / their private keys (never print these) |
| `audio_tools/make_voice.py` | voices: kokoro (free, offline, voice am_puck: the narrator of every episode), edge (free), elevenlabs (key) |
| `new_character.py`, `CHARACTERS.md` | making characters |
| `bounce/STORY_PIPELINE.md` | all staging rules, sets, verbs, props, checks |
| `bounce/tools/plan_story.py` | plan.json format (docstring) -> animated segments |
| `bounce/render/`, `bounce/render/setlib/` | sets (built-in and saved) |
| `examples/demo/` | the smallest complete example (script.txt + plan.json) |
| `assets/` | characters, set models, sounds, textures, fonts |
