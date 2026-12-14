#!/usr/bin/env python3
"""Lock the character, lock the look: reusable AI video formula (<=1000 chars)."""
import os

ENTRY = (
    "CHARACTER LOCK: build a reference sheet first (front, side, 3/4, "
    "six expressions) and freeze identity anchors: [face shape, hair "
    "color/style, outfit, palette hex codes, proportions]. SCENE "
    "TEMPLATE: '[anchor block verbatim] + [action] in [location], "
    "[shot size], [camera move], [lighting], [style tag], negative: "
    "extra fingers, outfit change, new hairstyle.' CONTINUITY: same "
    "seed + reference image every shot; wardrobe and one signature "
    "prop never change; end each shot on the pose the next begins. "
    "VOICE: one voice profile [age, accent, pace, warmth], same "
    "settings, lip-sync to final audio only. QC: upscale last, check "
    "hands/eyes/logo per frame, fix flicker with frame interpolation. "
    "TROUBLESHOOT: face drift -> raise reference weight; outfit morph "
    "-> repeat anchor block; voice shift -> re-render audio, never "
    "re-prompt the scene; hands wrong -> crop tighter, regenerate."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
