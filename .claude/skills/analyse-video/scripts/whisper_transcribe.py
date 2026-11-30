"""Transcrit un fichier audio en local avec Whisper (faster-whisper). Rien n'est envoyé sur Internet,
hormis le téléchargement du modèle au premier lancement.

Usage :
  python whisper_transcribe.py AUDIO.mp3 SORTIE_DIR [--lang fr] [--model small] [--device auto]

Sorties dans SORTIE_DIR :
  transcription.txt          texte brut, un segment par ligne
  transcription_horodatee.md lignes "**[mm:ss]** texte" (hh:mm:ss au-delà d'une heure)

Codes retour : 0 OK, 1 erreur, 4 faster-whisper absent (pip install faster-whisper).
"""
import argparse
import subprocess
import sys
import time
from pathlib import Path


def stamp(sec, long_audio):
    sec = int(sec)
    h, m, s = sec // 3600, sec % 3600 // 60, sec % 60
    return f"{h:02d}:{m:02d}:{s:02d}" if long_audio else f"{m:02d}:{s:02d}"


def load_audio(path):
    """Décode l'audio avec FFmpeg en 16 kHz mono (évite les incompatibilités PyAV / faster-whisper)."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio")
    ap.add_argument("out")
    ap.add_argument("--lang", default=None, help="Code langue ISO (fr, en, es…). Absent : détection automatique")
    ap.add_argument("--model", default="small",
                    help="tiny, base, small (défaut), medium, large-v3, large-v3-turbo. Plus gros = plus juste mais plus lent")
    ap.add_argument("--device", default="auto", help="auto, cpu ou cuda")
    a = ap.parse_args()

    audio = Path(a.audio).resolve()
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    if not audio.exists():
        print(f"Fichier introuvable : {audio}")
        return 1

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("faster-whisper absent : python -m pip install faster-whisper")
        return 4

    try:
        t0 = time.time()
        compute = "int8"
        if a.device in ("auto", "cuda"):
            try:
                import ctranslate2
                if ctranslate2.get_cuda_device_count() > 0:
                    compute = "float16"
            except Exception:
                pass
        model = WhisperModel(a.model, device=a.device, compute_type=compute)
        segments, info = model.transcribe(load_audio(audio), language=a.lang, vad_filter=True, beam_size=5)
        print(f"Langue : {info.language} ({info.language_probability:.0%}) · durée {info.duration:.0f} s · modèle {a.model}")
        long_audio = info.duration >= 3600

        segs = []
        for s in segments:  # générateur : la transcription se fait ici
            text = s.text.strip()
            if text:
                segs.append((s.start, text))
                if len(segs) % 20 == 0:
                    print(f"… {stamp(s.start, long_audio)} / {stamp(info.duration, long_audio)}")

        if not segs:
            print("Transcription vide (pas de parole détectée ?).")
            return 1
        (out / "transcription.txt").write_text("\n".join(t for _, t in segs) + "\n", encoding="utf-8")
        (out / "transcription_horodatee.md").write_text(
            "\n\n".join(f"**[{stamp(st, long_audio)}]** {t}" for st, t in segs) + "\n", encoding="utf-8")
        print(f"OK : {len(segs)} segments en {time.time() - t0:.0f} s -> {out / 'transcription.txt'}")
        return 0
    except FileNotFoundError:
        print("FFmpeg introuvable : l'installer (voir étape 0 du skill).")
        return 1
    except subprocess.CalledProcessError as e:
        print(f"FFmpeg n'a pas pu lire l'audio : {e.stderr.decode(errors='replace').strip()}")
        return 1
    except Exception as e:
        print(f"ERREUR : {e.__class__.__name__}: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
