# New series: "Out!" (tennis, 5 parts)

**Hero:** Specs, the line judge who lost his glasses. **Rival:** Jax (blond hair, blue hoodie), the shared rival of every series from now on.
**The town rule:** if your ball is called out, whatever it lands on disappears. Forever.
**What makes this series its own:** every rule is a real tennis word taken too seriously (out, love, let, game set match).

| Part | Rule | Story | Last picture |
|---|---|---|---|
| 1. OUT! | A ball called out makes things disappear | Jax makes the town vanish. Specs paints the whole court white, so every ball is on the line | Another Specs waves from his window, wearing his glasses |
| 2. The Double | What comes back is a double, and the town keeps only one | Specs has to beat a better Specs in one match | Everybody has a number over their head. His says 3 |
| 3. Let! | Shout "Let!" and you play the day again | Specs goes back to the first day to find the first him | He was the first person who ever shouted "out", and it took Jax's dog |
| 4. Love | Zero is called love. Score zero, and everybody who loves you forgets you | He loses to Jax, and even Mum forgets him | Jax forgets him too, so Jax was his friend all along |
| 5. Game, Set, Match | When the umpire says it, whatever is out stays out | Specs hits the dog's old ball out on purpose. Fetch! | The dog brings everything back, then one ball that is not a tennis ball |

Scripts: `scripts/tennis/tennis1.txt` to `tennis5.txt`. Plans: `examples/tennis1` to `tennis5`. Captions: `scripts/captions-tennis.md`.
Parts: `bounce/render/tennis_kit.py`, `bounce/tools/tennis_staging.py`, `tools/tennis_cast.py`, `bounce/tools/make_tennis_sfx.py`.

How to make one part again:

    python make_video.py new tennis1 --script scripts/tennis/tennis1.txt
    python make_video.py voice tennis1 --target 70
    python bounce/tools/add_silence.py bounce/clips/tennis1 64.5
    python examples/tennis1/make_plan.py bounce/clips/tennis1
    python make_video.py check tennis1
    python make_video.py final tennis1
    python bounce/tools/end_search.py bounce/clips/tennis1/out.mp4 finished_videos/tennis-1-out.mp4 --last 1.7 --y 0.2
