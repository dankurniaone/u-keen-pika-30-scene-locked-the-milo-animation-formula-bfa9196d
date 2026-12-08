"""Milo the Orange Cat and the Rain Lantern: scene-locked animation formula.

Writes the formula to $MAKEFUN_OUTPUT_DIR/entry.txt (gate: 1-1000 chars).
"""

import os

FORMULA = (
    "MILO FORMULA - Milo the Orange Cat and the Rain Lantern\n"
    "LOCK (verbatim every scene): Milo, ginger tabby, amber eyes, torn left ear, "
    "red scarf knotted right, white tail tip; brass lantern, 2700K warm glow, 60Hz hum.\n"
    "TEMPLATE: [LOCK] + [scene action] + wet cobblestones, rain, teal-amber grade, "
    "24fps, 16:9, slow dolly-in, shallow depth.\n"
    "SOUND (all scenes): rain loop -18dB + lantern hum -30dB + piano motif C-Am-F-G; "
    "no dialogue, purrs only.\n"
    "CHAIN: stills SDXL seed 7 > motion Kling 4s clips, cfg 7, 24fps > grade DaVinci "
    "LUT Rain-Amber, teal shadows/amber highlights > mix Reaper.\n"
    "WORKFLOW: 1) character sheet; 2) stills; 3) clips; 4) grade; 5) mix; "
    "6) QC frame-match vs sheet, reshoot drift over 5%.\n"
    "SCENES: S1 rainy street, Milo finds lantern; wide, rain -12dB. S2 alley, lantern "
    "lights path; tracking, hum -27dB. S3 rooftop, glow vs storm; low angle, rain -6dB. "
    "S4 lantern lit, Milo sleeps; close-up, hum -24dB, piano solo, glow warms street."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
