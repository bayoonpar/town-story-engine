# New series: "Out Cold" (boxing, 5 episodes)

**Hero:** Milo (big black hair, purple T-shirt, one yellow shoelace that never stays tied). He falls over forty times a day, and he always gets back up.
**Rival:** Jax, the champion with the golden belt. He has never fallen down. Not once.
**The town rule:** stay down for ten seconds, and you freeze forever.
**What makes this series its own:** every rule is a real boxing word taken too seriously (out cold, saved by the bell, shadow boxing, throw in the towel). The worst boxer wins, because he has had the most practice at getting up.

| Episode | Rule | Story | Last picture |
|---|---|---|---|
| 1. Out Cold | Ten seconds down, and you freeze | Mom catches Milo, slips on his shoelace and freezes | He knocks on the ice. Something knocks back |
| 2. Saved by the Bell | The bell wakes up everybody who's frozen, and only the champion can ring it | Milo falls over 39 times until Jax is tired, then he runs to the bell | The bell woke up his shadow, too. It stands up |
| 3. Shadow Boxing | If your shadow knocks you down, it takes your place | A shadow does all you do, so the whole town falls over on purpose | Jax never falls, so his shadow is still standing, and the real Jax is flat |
| 4. Throw in the Towel | The lower the sun, the bigger your shadow | The shadow eats the bell. Mom throws in the towel to save Milo, and she pays for it | The sun is down, and a giant hand picks him up |
| 5. The Last Round | You only lose when you stop getting up | The lamp right over the ring makes the giant tiny, and it trips on the shoelace | The ice cube is gone from the freezer. Tiny footprints |

Scripts: `scripts/boxing/boxing1.txt` to `boxing5.txt`. Plans: `examples/boxing1` to `boxing5`. Captions: `scripts/captions-boxing.md`.
Parts: `bounce/render/box_kit.py`, `bounce/tools/box_stage.py`, `tools/box_cast.py`, `bounce/tools/make_boxing_sfx.py`.

How to make one episode again:

    python make_video.py new boxing1 --script scripts/boxing/boxing1.txt
    python make_video.py voice boxing1 --target 48
    python examples/boxing1/make_plan.py bounce/clips/boxing1
    python make_video.py check boxing1
    python make_video.py final boxing1
    python bounce/tools/end_search.py bounce/clips/boxing1/out.mp4 finished_videos/boxing_1.mp4 --last 1.5
