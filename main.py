"""Entry for make.fun: Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes one repeatable animation-video formula to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Formula family (recipe/plan, not a joke):
prompt template with slots, numbered workflow, tool chain with exact settings,
character lock (sheet + fixed seed 424242 + reference image), sound lock
(one voice, rain + piano + meow mix levels), quality lock (9:16, 24fps,
Pixar-style 3D, soft warm lighting), applied scene by scene to Milo the
Orange Cat and the Rain Lantern, ending with how consistency carries over.
"""

import os

# Deterministic by construction: ENTRY is a fixed string, no time, random,
# environment or network input — every run writes byte-identical output.
ENTRY = """FORMULA: [CHAR]+[ACTION]+[LIGHT]+[SOUND] — seed 424242, ref milo.png, 9:16 1080x1920, 24fps, Pixar-style 3D, soft warm light, motion 0.3 slow.
CHAR SHEET (paste in every scene): Milo, small orange tabby cat, big green eyes, blue knitted scarf.
WORKFLOW: 1 Lock sheet, seed 424242, ref image. 2 Write 3 scene prompts from the template. 3 Generate video (Kling/Pika), 4s per scene. 4 Record Milo's voice once (ElevenLabs, warm meow), reuse the clip. 5 Mix: rain -18dB, piano -24dB, meow -12dB. 6 Grade once (DaVinci), apply the same LUT to all scenes. 7 QC: freeze frame 1 vs last frame of previous scene — same cat, scarf, light, or re-render.
SCENES: 1 Milo walks alone in drizzle, lantern unlit, grey-blue light. 2 Lantern glows warm gold, rain turns to sparkles. 3 Milo shares the light with friends under one big umbrella.
CARRY-OVER: same sheet, seed, ref, LUT and voice file in every scene; compare frame 1 with the last frame of the previous scene before rendering the next."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
