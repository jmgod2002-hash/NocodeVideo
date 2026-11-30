"""Extrait une image toutes les N secondes d'une vidéo avec ffmpeg.

Usage : python keyframes.py VIDEO.mp4 SORTIE_DIR [--every 15] [--max 40]
Les images sont nommées frame_mm-ss.jpg (horodatage dans la vidéo).
Si la vidéo est longue, l'intervalle est élargi pour ne pas dépasser --max images.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path


def duration(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", video],
                       capture_output=True, text=True)
    return float(json.loads(r.stdout)["format"]["duration"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("out")
    ap.add_argument("--every", type=float, default=15)
    ap.add_argument("--max", type=int, default=40)
    a = ap.parse_args()

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    dur = duration(a.video)
    every = max(a.every, dur / a.max)
    t = min(1.0, dur / 2)
    n = 0
    while t < dur:
        name = out / f"frame_{int(t // 60):02d}-{int(t % 60):02d}.jpg"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", a.video,
                        "-frames:v", "1", "-vf", "scale='min(1280,iw)':-2", "-q:v", "3", str(name)], check=True)
        n += 1
        t += every
    print(f"{n} images (toutes les {every:.0f}s, durée {dur:.0f}s) -> {out}")


if __name__ == "__main__":
    sys.exit(main())
