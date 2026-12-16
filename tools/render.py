"""Render a lecture script to MP3 with the Kokoro TTS model.

Usage: python3 -I tools/render.py SCRIPT.txt OUT.mp3 [voice_a] [voice_b] [speed]
Expects the model files in ~/kokoro/ (tools/setup.sh downloads them).

Paragraphs (blank-line separated) are rendered one at a time with a short pause between them.
Two-host scripts: start a paragraph with [A] or [B] to switch speaker. The tag is not spoken,
and the speaker stays the same for following paragraphs until the next tag. Untagged scripts
are read entirely by voice_a. Voices starting with "b" (British) get the en-gb accent.
"""
import os, re, sys, subprocess, tempfile
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

args = sys.argv[1:]
src, out = args[0], args[1]
voice_a = args[2] if len(args) > 2 else "af_heart"
voice_b, speed = "bm_george", 1.2
rest = args[3:]
if rest and re.fullmatch(r"[0-9.]+", rest[-1]):
    speed = float(rest.pop())
if rest:
    voice_b = rest[0]
voices = {"A": voice_a, "B": voice_b}

home = os.path.expanduser("~/kokoro")
k = Kokoro(os.path.join(home, "kokoro.onnx"), os.path.join(home, "voices.bin"))

tag = re.compile(r"^\[(A|B)\]\s*")
paras = [p.strip() for p in open(src).read().split("\n\n") if p.strip()]
pieces, sr, speaker, prev = [], 24000, "A", None
for i, p in enumerate(paras):
    m = tag.match(p)
    if m:
        speaker, p = m.group(1), p[m.end():].strip()
    if not p:
        continue
    voice = voices[speaker]
    lang = "en-gb" if voice.startswith("b") else "en-us"
    samples, sr = k.create(p, voice=voice, speed=speed, lang=lang)
    if prev is not None:
        # A quicker handoff between hosts than between one host's paragraphs keeps the dialogue lively.
        gap = 0.35 if speaker != prev else 0.6
        pieces.append(np.zeros(int(sr * gap), dtype=samples.dtype))
    pieces.append(samples)
    prev = speaker
    print(f"{i + 1}/{len(paras)}", flush=True)

with tempfile.TemporaryDirectory() as d:
    wav = os.path.join(d, "out.wav")
    sf.write(wav, np.concatenate(pieces), sr)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav,
                    "-codec:a", "libmp3lame", "-b:a", "48k", "-ac", "1", out], check=True)
print("wrote", out)
