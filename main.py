#!/usr/bin/env python3
"""Write one reusable AI-video formula that locks character, voice and finish.

The formula is deliberately dense (under the 1,000-character gate): a
reference sheet with fixed identity anchors, a slot-based shot prompt with a
negative prompt, continuity rules, a single locked voice with lip-sync and
mix levels, a finishing chain, and a troubleshooting line.
"""

import os

FORMULA = """LOCK THE LOOK (swap slots)
1 REF:[Mika,9,round face,amber eyes,black bob+red clip,teal hoodie,mustard shorts,3.5-head] front/side/back,6 faces,4 poses,hex palette,outfit/prop close-ups,plain bg. 5 fixed anchors=REF.
2 SHOT:'[REF+anchors],[action/emotion],[place/time],[ECU/CU/MS/WS,lens,move],[light],[flat2D,thick outline],same character --ref REF --seed42 --ar16:9' Neg:'new face/hair/outfit,extra fingers,morph,text,blur,flicker'
3 KEEP:same seed+REF; LoRA/IP-Adapter .7-.9 if able; lock wardrobe/props/bg; last frame=next first; cut on action,match eyeline; audit anchors@200%,regen drift.
4 SOUND:1 voice[warm girl,140wpm,pitch+2],same TTS/settings; dialogue first,12w max/shot,.3s pauses; lip-sync waveform+stressed vowels; ambience-30dB,music-18dB under voice,SFX on seen action.
5 FINISH:best take>deflicker>inpaint hands/face>12>24fps>upscale2x last;1080p H.264/24fps AAC48k -14LUFS.
FIX:drift>ref+ motion-; swap>repeat anchors+Neg; lip lag>shift audio2f; flicker>same seed,slower camera."""


def main() -> None:
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORMULA + "\n")


if __name__ == "__main__":
    main()
