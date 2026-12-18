#!/usr/bin/env python3
"""
Synthesize authentic Taiwanese Hokkien (Taigi) MP3 audio for any oLearn/Taiwanese unit
using ga642381/OmniVoice-Taigi-SuiSiann (from Tâi-lô romanization).

Run with the omnivoice Python 3.12 venv:
  /Users/nick-mini-26/.venvs/omnivoice/bin/python Taiwanese/scripts/synth_omnivoice_taigi.py --unit physio
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "ga642381/OmniVoice-Taigi-SuiSiann"


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", text)).strip()


def load_unit_items(unit_key: str) -> list[dict]:
    sys.path.insert(0, str(ROOT / "scripts"))
    import tw_record_studio as studio
    if unit_key not in studio.UNITS:
        raise SystemExit(f"Unknown unit '{unit_key}'. Available: {list(studio.UNITS.keys())}")
    return studio.UNITS[unit_key]["items"]


def main():
    ap = argparse.ArgumentParser(description="Synthesize Taiwanese MP3s with OmniVoice-Taigi-SuiSiann")
    ap.add_argument("--unit", required=True, help="Unit key in tw_record_studio.UNITS (e.g. physio, time)")
    ap.add_argument("--speed", type=float, default=1.0, help="Speaking rate (default 1.0)")
    ap.add_argument("--seed", type=int, default=1234)
    ap.add_argument("--device", default=None, help="mps / cuda:0 / cpu (auto if omitted)")
    args = ap.parse_args()

    items = load_unit_items(args.unit)
    out_dir = ROOT / "audio" / args.unit
    out_dir.mkdir(parents=True, exist_ok=True)

    import soundfile as sf
    import torch
    from huggingface_hub import snapshot_download
    from omnivoice import OmniVoice

    device = args.device or ("cuda:0" if torch.cuda.is_available() else ("mps" if torch.backends.mps.is_available() else "cpu"))
    dtype = torch.float16 if device.startswith("cuda") else torch.float32
    print(f"Loading {REPO} on {device} ({dtype})...")
    model_root = Path(snapshot_download(REPO))
    model = OmniVoice.from_pretrained(str(model_root), device_map=device, dtype=dtype)
    sr = model.sampling_rate
    ref_audio = str(model_root / "ref" / "ref.wav")
    ref = json.loads((model_root / "ref" / "ref.json").read_text(encoding="utf-8"))
    ref_text = ref["tailo"]

    def synth_to_mp3(tailo_text: str, dst_mp3: Path):
        text = normalize_text(tailo_text)
        torch.manual_seed(args.seed)
        audio = model.generate(
            text=text,
            language="nan",
            ref_audio=ref_audio,
            ref_text=ref_text,
            denoise=False,
            num_step=32,
            speed=args.speed,
        )
        wav_tmp = dst_mp3.with_suffix(".wav")
        sf.write(str(wav_tmp), audio[0], sr, subtype="PCM_16")
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav_tmp), "-codec:a", "libmp3lame", "-qscale:a", "3", str(dst_mp3)],
            check=True,
        )
        wav_tmp.unlink(missing_ok=True)
        sec = len(audio[0]) / sr
        print(f"  OK {dst_mp3.name:28s} ({sec:.2f}s) <- {text}")

    for idx, it in enumerate(items, 1):
        slug = it["slug"]
        print(f"[{idx}/{len(items)}] {it['zhWord']} ({it['twWord']})")
        synth_to_mp3(it["tailo"], out_dir / f"{slug}_tw.mp3")
        synth_to_mp3(it["twSentTailo"], out_dir / f"{slug}_tw_sent.mp3")

    print(f"Done! Upgraded {len(items) * 2} Taiwanese MP3 clips in {out_dir}")


if __name__ == "__main__":
    main()
