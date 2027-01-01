# Tiger Woods: the true story (tiger1 to tiger4)

Told straight: normal sizes, no magic, no make-believe rules. This series opens with "In this world" instead of "In this town":
its plans carry `"opening": "In this world"` (see `STORY_PIPELINE.md` 0a). Made-up faces, no logos or badges.

**Places** (`bounce/render/tiger_kit.py`, people stand round the origin)

| name | what |
|---|---|
| `tw_green` | a big tournament green: fans on a bank, pink bushes, pines. No hole in it: put `hole_cup` where you need it |
| `tw_tee` | the start of a hole, the fairway runs to screen right, fans |
| `tw_quiet` | the same hole with nobody there (nice with the look `dusk`) |
| `tw_sea` | a green on a cliff by the ocean |
| `tw_links` | a course in Britain: dunes, old stone houses, a church tower |
| `tw_water` | a short hole over water: tee at the origin, water x -33 to -9, its green at (-20.5, -11.4), 1.84 high |
| `tw_studio` | a TV studio of 1978 |
| `tw_awards` | a tall blue hall with spotlights, for cups |
| `tw_clinic` | a tall bright clinic room |

**Things**: `hole_cup`, `tall_tee`, `long_grass`, `putt_mat`, `us_cup`, `open_jug`, `pga_cup`, `green_coat` (on a stand), `plinth` (3 high),
`champ_block`, `rank_tower` (52 high, a ranking number every 8 studs), `rank_screen` (the number comes as a sign at z 7.55), `tv_cam`, `on_air`,
`old_tv` (open screen: a small person can stand in it, floor at z 1.9), `leg_scan`, `knee_scan`, `spine_scan`, `spine_fixed`, `crutches`, `news_leg`,
and the score boards `tour_...` (on posts, the text starts at z 5.6, so people can stand in front; the words are in `BOARDS`).

**People** (`tools/tiger_cast.py`): `tw_kid` (play it at size 0.5), `tw_red` (last days), `tw_blue` (other days), `tw_coat` (green jacket), `tw_home`,
`bob_may`, `rocco_m`, `moli_f`, `tv_comic`.

**Staging helpers** (`bounce/tools/tiger_stage.py`): `drive` (full swing, the ball flies off), `putt` (drops, or misses with `over=`), `roll`, `stride`
(a walk, `limp=True` for the bad leg), `prize` (lifts a cup), `clap`, `see` (a shot of so many studs wide and high), `done` (writes the plan).
People lifting a cup have it in front of the forehead: put the spoken words low (`words_at` 0.9).
