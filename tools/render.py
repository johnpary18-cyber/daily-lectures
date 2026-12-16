"""Render a lecture script to MP3 with the Kokoro TTS model.

Usage: python3 -I tools/render.py SCRIPT.txt OUT.mp3 [voice_a] [voice_b] [speed]
Expects the model files in ~/kokoro/ (tools/setup.sh downloads them).

Paragraphs (blank-line separated) are rendered one at a time.
Two-host scripts: start a paragraph with [A] or [B] to switch speaker. The tag is not spoken,
and the speaker stays the same for following paragraphs until the next tag. Untagged scripts
are read entirely by voice_a. Voices starting with "b" (British) get the en-gb accent.

Pauses (see docs/pacing-research.md for where these numbers come from). Kokoro already leaves
about 0.1 s of silence at the edges of each clip, so the inserted gaps are 0.1 s shorter than
the pause a listener hears:
  - speaker change: about 0.25 s heard. Real two- and three-host shows hand off faster than
    a speaker pauses mid-thought.
  - same speaker, new paragraph: about 0.45 s heard.
  - a paragraph that is exactly [beat]: about 0.9 s heard. A deliberate pause after a key
    takeaway or before a reveal. The script rules limit how often it appears.
"""
import os, re, sys, subprocess, tempfile
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

HANDOFF_GAP, PARAGRAPH_GAP, BEAT_GAP = 0.15, 0.35, 0.8

args = sys.argv[1:]
src, out = args[0], args[1]
voice_a = args[2] if len(args) > 2 else "af_heart"
voice_b, speed = "am_michael", 1.1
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
pieces, sr, speaker, prev, beat = [], 24000, "A", None, False
for i, p in enumerate(paras):
    if p.lower() == "[beat]":
        beat = True
        continue
    m = tag.match(p)
    if m:
        speaker, p = m.group(1), p[m.end():].strip()
    if not p:
        continue
    voice = voices[speaker]
    lang = "en-gb" if voice.startswith("b") else "en-us"
    samples, sr = k.create(p, voice=voice, speed=speed, lang=lang)
    if prev is not None:
        gap = BEAT_GAP if beat else (HANDOFF_GAP if speaker != prev else PARAGRAPH_GAP)
        pieces.append(np.zeros(int(sr * gap), dtype=samples.dtype))
    beat = False
    pieces.append(samples)
    prev = speaker
    print(f"{i + 1}/{len(paras)}", flush=True)

with tempfile.TemporaryDirectory() as d:
    wav = os.path.join(d, "out.wav")
    sf.write(wav, np.concatenate(pieces), sr)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav,
                    "-codec:a", "libmp3lame", "-b:a", "48k", "-ac", "1", out], check=True)
print("wrote", out)
