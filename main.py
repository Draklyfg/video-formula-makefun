import os

TEXT = (
    "FORMULA: [STYLE] [CHAR] [ACTION] [SET] [LIGHT] [CAM] [MOTION]. "
    "WORKFLOW: 1 sheet+ref; 2 seed lock; 3 stills; 4 img2vid; 5 mix; 6 QC. "
    "TOOLS: Midjourney v6.1 stills; Kling 2.1 img2vid; ElevenLabs v3 voices; "
    "CapCut; Topaz upscale. "
    "CHAR LOCK: Milo=small orange tabby, big green eyes, blue knitted scarf; "
    "ref milo_ref.png every prompt; seed 4177; "
    "neg: extra limbs, wrong scarf, eye drift, morphing. "
    "SOUND LOCK: Milo voice 'Milo-warm' (ElevenLabs clone, stability .45, "
    "same take); rain loop -18dB; piano 60bpm C major, same stem; "
    "meow once per scene, same file. "
    "QUALITY LOCK: 9:16 1080x1920, 24fps, Pixar-style 3D, soft warm light, "
    "motion 4/10, slow push-in, 1 shot/scene, no jump cuts. "
    "S1: Milo walks alone in gentle rain, lantern unlit, cool grey-blue. "
    "S2: lantern lights warm gold, rain turns to sparkles, glow on fur. "
    "S3: Milo+friends share light under one big umbrella, warm glow. "
    "CARRY: last frame S(n)=first ref S(n+1); same seed/ref/voice/LUT; "
    "rerun=same inputs, same output."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
