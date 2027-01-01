# The parts of each story

Every new story keeps its things in its **own** files. The engine finds them by itself, so two stories made at the same
time never change the same lines and never block each other's merge.

| what | where |
|---|---|
| how things look | `bounce/render/<story>_kit.py`, with a `PROPS = {...}` list at the end |
| sizes, seats, table tops, words | `bounce/parts/<story>.json` |
| notes: what there is and how to use it | `bounce/parts/<story>.md` |
| places | `bounce/render/setlib/<place>.py` + `.json` |

**Never** add a new story to `render/proplib.py`, `core/propinfo.py`, `core/picture_words.json` or `STORY_PIPELINE.md`.
Older stories are still listed there: leave them where they are. Read the `.md` files here as well as `STORY_PIPELINE.md`.

`bounce/parts/<story>.json` (leave out what you don't need):

```json
{
 "props": {"big_shoe": {"size": [4.0, 2.0, 3.0]}, "tiny_flag": {"size": [0.6, 0.2, 1.4], "hand": true}},
 "seats": {"my_place": {"bench": [0.0, -4.7, 0.0, 1.58]}},
 "surfaces": {"my_place": {"table": [-4.0, -4.4, 4.0, -1.6, 3.1]}},
 "words": {"home": ["prop:big_shoe"], "flag": ["held:tiny_flag"]}
}
```

- A size is x, y, z in studs. `hand`, `grip` and `hold_rot` work as in `core/propinfo.py`. A seat is x, y, yaw, height. A table top is x0, y0, x1, y1, z.
- `words`: when the script says this word, these may show it. They are added to what `core/picture_words.json` already knows.
- Every thing needs a name nobody has used yet. `python make_video.py parts` lists them all, and `check` says SAME NAME if one is taken (the older one is kept, so old videos never change).

**Was a branch started before this?** When it gets the latest main and `proplib.py`, `propinfo.py`, `picture_words.json` or
`STORY_PIPELINE.md` clash: keep main's version of that file, and move the branch's own lines into its two files here.
