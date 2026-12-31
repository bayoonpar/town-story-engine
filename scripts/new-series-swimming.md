# New series: "Sink or Swim" (swimming, 5 parts)

**Hero:** Milo, the little brother with orange armbands. He can't swim, and he tells the story. **Rival:** Jax.
**Also:** Kai (12, the fastest swimmer in town), Grandma, the Lifeguard (he never gets in the water), the Crocodile.
**The town rule:** whatever stroke you swim, you become.
**What makes this series its own:** every part is one real swimming stroke, taken too seriously. No ball, no umpire.

| Part | Rule | Story | Last picture |
|---|---|---|---|
| 1. Butterfly | Swim butterfly, turn into one | Kai wins the race and grows wings. The Lifeguard puts him in a jar | An empty jar with Milo's name on it |
| 2. Doggy paddle | Swim it, turn into a dog | Milo turns into a dog on purpose to get through the dog flap and free Kai | Jax puts a lead on him: "You're mine now" |
| 3. Backstroke | You go back. One length, one year | Milo is himself again, but the waves push Kai back to a baby. Milo pulls the plug | Two yellow eyes open in the empty deep end |
| 4. Front crawl | You come out crawling, with teeth | The Crocodile is the real lifeguard. The man in the chair can't swim. A word is painted over: FREE... | The armbands pop and the water goes over his head |
| 5. Freestyle | Swim it your own way, be anything you like | Milo floats, swims badly, and picks himself. He teaches the man in the chair | The whole town is a pool, and everybody is doing the butterfly |

**Kind and safe:** part 5 says the real advice: don't fight the water, lie back, and float. Nobody is laughed at in the end.

Scripts: `scripts/swimming/swim1.txt` to `swim5.txt`. Plans: `examples/swim1` to `swim5`. Captions: `scripts/captions-swimming.md`.
Parts: `bounce/render/swim_kit.py`, `bounce/tools/swim_staging.py`, `bounce/tools/swim_poses.py`, `tools/swim_cast.py`, `bounce/tools/make_swim_sfx.py`.

How to make one part again (the voice is raised once, by the mix; never raise it again):

    python make_video.py new swim1 --script scripts/swimming/swim1.txt
    python make_video.py voice swim1
    python bounce/tools/add_silence.py bounce/clips/swim1 48.2
    python examples/swim1/make_plan.py bounce/clips/swim1
    python make_video.py check swim1
    python make_video.py final swim1
    python bounce/tools/end_search.py bounce/clips/swim1/out.mp4 finished_videos/Swimming_Episode_1.mp4 --last 1.7 --y 0.2
