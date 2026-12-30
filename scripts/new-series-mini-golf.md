# New series idea: "That's Why It's Called MINI Golf"

**The one-line idea:** In this town, every bad putt makes you smaller. Forever. And at the bottom of the last hole
there is a tiny town full of everybody who ever got lost, ruled by King Putt.

**Why it could work**
- You can see the rule in one second: a person shrinks. No golf knowledge needed.
- It is still all golf: putters, par, bunkers, water, windmills, scorecards, the nineteenth hole.
- The hero is on the losing end in exactly the way that wins: he is the shortest kid in town.
- Every episode ends on a door the viewer wants opened.
- It looks new next to Golf Town: small people, giant golf things.

**Who is in it**
- **Ollie**: the shortest kid in town. Never plays. Notices small things, because he is one.
- **Ruby**: Ollie's big sister. Best putter in town. Now his little sister.
- **The Crocodile**: hole nine. It cheats. Later it changes sides.
- **King Putt**: a tiny king with a giant crown. He keeps everybody small so that he is the tallest.
- **The teacher in the lunchbox** and **the baker in the cupcake**: running jokes in every episode.

**The season (5 episodes)**

| ep | title | the rule | what happens | it ends on |
|---|---|---|---|---|
| 1 | It's Called MINI Golf | every bad putt makes you smaller | Ollie goes down hole nine after Ruby | "Nobody leaves," says King Putt |
| 2 | Lost Ball | every lost golf ball falls into Tiny Town, and whoever it hits works for the King | Ollie and Ruby hide in a rain of giant golf balls, and find one with Mom's name on it | Mom is looking for them, and she is about to putt |
| 3 | Don't Touch the Sand | the bunker is a desert, and it swallows whoever stands still | they cross it on a lost golf tee, chased by an ant as big as a horse | the ant is wearing Dad's watch |
| 4 | The Gimme | say "gimme" and you get anything you want, but the King gets something of yours | Ruby says it to save Ollie, and loses her putting | the King makes Ollie play him, one hole, winner keeps the town |
| 5 | King Putt | the lowest score wins, always | the King is hiding the truth: he is the smallest of all, on stilts under that crown | everybody grows back, except one, who likes the cupcake |

**The secret that pays off in episode 5:** golf is the only game where the *smallest* number wins. So the smallest
person has been winning all along. It is said as a joke in episode 2 and wins the last hole in episode 5.

## Episode 1 script: It's Called MINI Golf
length: about 53 s with the opening | words: 219 + the opening
rule: every bad putt makes you smaller, forever
loophole: the crocodile only looks for golf balls -> somebody smaller than a ball can walk right past it
cliffhanger: Ollie is found by King Putt. "Nobody leaves."
status: APPROVED on 30 Dec 2026 (cut from 278 words, because most viewers leave before 20 s). The Episode 2 test picks the opening: danger = A, surprise = B

**Opening A (danger):** I'm smaller than a golf ball. And I'm inside a crocodile.
First picture: tiny Ollie running over a huge tongue, giant teeth closing behind.
**Opening B (surprise):** My big sister just shrank. Now she's my little sister.
First picture: Ruby shrinks from tall to knee-high, clunk, clunk.

**Then, the same for both:**

In this town, every bad putt makes you smaller. Forever. My teacher missed one. Now she fits in a lunchbox. The baker missed five. He lives in a cupcake. I'm Ollie, the shortest kid in town, so I never play. But there's one secret rule. Beat hole nine, and everybody grows back. Nobody ever has. Because hole nine is the crocodile. And the crocodile cheats. My big sister Ruby tried it. Her putt was perfect. The crocodile shut its mouth. Clunk. She got smaller. Nine putts later, my big sister was my little sister. Then the crocodile sneezed. She blew away, right down the hole. Ruby! I grabbed her putter. The crocodile laughed so hard, it dropped a tooth. I putted. Clunk. Again. Clunk. Soon I was smaller than the ball. And that's when I realized. The crocodile only looks for balls. It never looks for me. So I climbed inside the tooth, and I walked. Over the giant tongue. "Who's tickling me?" said the crocodile. Too late. I jumped down the hole. But the bottom wasn't dark. It had lights. It had streets. And there was Ruby, waving. "Don't wave back," she whispered. "He'll see you." Then a giant golden crown came round the corner. "Welcome to my town," said King Putt. "Nobody leaves." Follow for Episode 2.

## Built so far (all in the program, ready to stage)
- **Characters:** `ollie` (size 0.72), `ruby`, `king_putt`. They are painted by `tools/painted_cast.py`.
- **The crocodile:** creature `croc[:shut|:half|:open|:wide][:laugh|:sneeze|:mad|:tickle][:notooth][:notongue]`.
- **Places:** `mini_nine` (hole nine), `croc_mouth` (inside him), `tiny_town`.
- **Things:** `lunchbox`, `cupcake`, `croc_tooth` (a cartoon tooth costume; Ollie's face looks out of the cavity. Never make it
  white and pointed with two eye holes: that looks like a hood), `mouth_teeth`.
- **People can shrink:** `{"who": "ruby", "do": "shrink", "to": 0.65, "at": "w3"}`.

- **Voice and staging:** done. `examples/mini1/make_plan.py` directs the story (`mini1`) and both openings (`mini1_A`, `mini1_B`).
  `python bounce/tools/join_opening.py bounce/clips/mini1_A bounce/clips/mini1 bounce/clips/mini1_full_A` puts an opening in front.

- **Episode 1:** finished (`finished_videos/mini_golf_1_opening_A.mp4` and `_B.mp4`). Captions: `scripts/captions-mini-golf-1.md`.
- **Episodes 2 to 5:** the owner asked for finished videos without seeing scripts or pictures first (30 Dec 2026). Scripts:
  `scripts/mini/mini2.txt` ... `mini5.txt`. Staging: `examples/mini2` ... `mini5`. Videos: `finished_videos/mini_golf_2.mp4` ... `_5.mp4`.
  Captions: `scripts/captions-mini-golf-2.md` ... `-5.md`.

Episode 1 is finished in both versions. Post only ONE opening, the kind that won the Golf Town episode 2 test.

## Two spare ideas
1. **The Caddie**: "In this town, your caddie has to carry everything you say." Say your bag weighs a ton, and it does.
2. **Night Golf**: "In this town, if you're still on the course when it gets dark, you become the flag." Hole by hole,
   a race against the sunset.
