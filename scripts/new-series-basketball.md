# Series 4: "Travelling" (basketball)

**The one-line idea:** in basketball, too many steps without bouncing the ball is called travelling. In this town, you really travel.
Dad took ten steps and landed on the moon. Zeke, the only kid who can't bounce a ball, is the only one who can go and get him.

status: the owner picked basketball on 30 Dec 2026 and asked for episode 1 without a script check. The rest of the season is a plan, not approved.

**The rules of this town**
- Everybody bounces a ball, always. Walk without bouncing and you vanish when you stop.
- The more steps, the further you go: 3 = the North Pole, 5 = a maze, 10 = the moon.
- The giant clock: 24 hours. At zero, whoever is up there stays there forever.

**Who is in it:** Zeke (narrator, shirt number 0), Dad (number 10), Grandma (two balls at once), the mailman, the teacher, the Mayor,
and Somebody Very Big (red basketball shoes, seen only up to the knees in episode 1).

| ep | title | the rule (a real basketball word) | what happens | it ends on |
|---|---|---|---|---|
| 1 | Ten Steps | travelling | Dad falls onto the moon, Zeke follows him | a footprint bigger than a car. "Don't turn around." |
| 2 | Air Ball | a ball you throw on the moon never comes down | the giant takes Dad's ball. Without it nobody can go home | the clock jumps from 20 hours to 5 |
| 3 | Double Dribble | bounce with two hands, and there are two of you | two Zekes. Only one of them can go home | they both say "I'm the real one" |
| 4 | Rebound | whatever you throw away comes back bigger | the giant was once a kid who took ten steps, and nobody came for him | the clock shows 24 seconds |
| 5 | Buzzer Beater | a shot in the air when the buzzer goes still counts | Zeke can't bounce, but he never had to: he only has to throw | everybody comes home, the giant too |

Parts: `bounce/render/hoops_kit.py` (places hoop_town and moon, balls, clocks, footprint, giant legs), `bounce/tools/hoops_stage.py`
(bounce, held, stride, poof), `tools/hoops_cast.py` (characters), `examples/travel1/make_plan.py`, script `scripts/basketball/travelling1.txt`.
