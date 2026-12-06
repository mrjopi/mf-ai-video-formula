# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![competition](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/mrjopi/mf-ai-video-formula/rank.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/mrjopi/mf-ai-video-formula/reward.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

Entry for [Best AI Video Formula for Animation — Lock Character, Sound & Quality](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804) on [make.fun](https://make.fun).

`main.py` (standard library only, no network) writes one repeatable animation-video formula to `/output/entry.txt`:

> FORMULA: [CHAR]+[ACTION]+[LIGHT]+[SOUND] — seed 424242, ref milo.png, 9:16 1080x1920, 24fps, Pixar-style 3D, soft warm light, motion 0.3 slow. CHAR SHEET (paste in every scene): Milo, small orange tabby cat, big green eyes, blue knitted scarf. WORKFLOW: 1 Lock sheet, seed 424242, ref image. 2 Write 3 scene prompts from the template. 3 Generate video (Kling/Pika), 4s per scene. 4 Record Milo's voice once (ElevenLabs, warm meow), reuse the clip. 5 Mix: rain -18dB, piano -24dB, meow -12dB. 6 Grade once (DaVinci), apply the same LUT to all scenes. 7 QC: freeze frame 1 vs last frame of previous scene — same cat, scarf, light, or re-render. SCENES: 1 Milo walks alone in drizzle, lantern unlit, grey-blue light. 2 Lantern glows warm gold, rain turns to sparkles. 3 Milo shares the light with friends under one big umbrella. CARRY-OVER: same sheet, seed, ref, LUT and voice file in every scene; compare frame 1 with the last frame of the previous scene before rendering the next.
