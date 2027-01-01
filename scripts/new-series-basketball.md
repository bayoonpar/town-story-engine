# Series 4: "Travelling" (basketball)

**The one-line idea:** in basketball, too many steps without bouncing the ball is called travelling. In this town, you really travel.
Dad took ten steps and landed on the moon. Zeke, the only kid who can't bounce a ball, is the only one who can go and get him.

status: the owner picked basketball on 30 Dec 2026 and asked for the whole season without a script check. Episodes 2 to 5 were made overnight, 30 to 31 Dec 2026.

**The rules of this town**
- Everybody bounces a ball, always. Walk without bouncing and you vanish when you stop.
- The more steps, the further you go: 3 = the North Pole, 5 = a maze, 10 = the moon.
- The giant clock: 24 hours. At zero, whoever is up there stays there forever.

**Who is in it:** Zeke (narrator, shirt number 0), Dad (number 10), Grandma (two balls at once), the mailman, the teacher, the Mayor,
and Somebody Very Big (Stretch, the giant: red basketball shoes, seen only up to the knees in episode 1).

| ep | title | the rule (a real basketball word) | what happens | it ends on |
|---|---|---|---|---|
| 1 | Ten Steps | travelling: ten steps sends you to the moon | Dad falls onto the moon, Zeke follows him | a footprint bigger than a car. "Don't turn around." |
| 2 | Air Ball | miss a shot and the ball lands on the moon | the giant, Stretch, keeps Dad's ball; they get it back and bounce home, but Dad uses two hands | somebody taps Zeke on the shoulder: a second Dad |
| 3 | Double Dribble | bounce with two hands, and there are two of you | one guess to find the real Dad: he is the one who drops his ball to catch Zeke | Dad's ball comes back bigger than a house |
| 4 | Rebound | whatever you throw away comes back bigger | Stretch followed them home; he is a kid who took ten steps, and nobody came for him | 24 seconds, and the moon takes the whole town |
| 5 | Buzzer Beater | a ball in the air at the buzzer still counts | Zeke can't bounce, but he only has to throw | everybody is saved; then a ball with ZEKE on it falls from the moon |
| 6 | Steal | if they steal your ball, they become you | two Zekes and one minute; the narrator is the thief and doesn't know it (brand new shoes, no moon dust) | Dad hugs the other one. "So if he's the real Zeke, who am I?" |

Parts: `bounce/render/hoops_kit.py` (places hoop_town and moon, balls, clocks, footprint, giant legs), `bounce/tools/hoops_stage.py`
(bounce, held, stride, poof), `tools/hoops_cast.py` (characters), `examples/travel1/make_plan.py`, script `scripts/basketball/travelling1.txt`.
Episodes 2 to 5: `bounce/render/hoops_kit2.py` (ball mountain, giant clocks, donut, sock, squashed car, big moon), `bounce/tools/hoops_stage2.py`
(giant, ride, fly, roller, floaters), `examples/travel2` to `travel5`, scripts `scripts/basketball/travelling2.txt` to `5.txt`.
Steal: `bounce/render/steal_kit.py`, `tools/steal_cast.py`, `examples/steal/make_plan.py`, notes in `bounce/parts/steal.md`.
