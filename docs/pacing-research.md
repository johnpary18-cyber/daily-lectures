# Pacing research: how three real podcasts sound

Done 2026-12-16 so the Daily Lecture sounds more like a real show. One recent episode of each, 20 minutes analyzed per show (after the opening ads where possible):

- **Huberman Lab**, "Essentials: The Science of Meditation" (Dec 10, 2026). Solo teaching episode: the model for the lecturer.
- **Money Stuff: The Podcast** (Bloomberg), "Alpha Never Sleeps" (Dec 4, 2026). Two hosts: the model for back-and-forth between two smart friends.
- **Lemonade Stand**, Ep. 091 "The US Is Shrinking" (Dec 2, 2026). Three hosts: the model for walking through a story.
- **Ours**: Episode 001 (electricity merit order), as rendered before these changes (Kokoro, 1.2x).

Method: transcribed with whisper.cpp (small.en with speaker-turn detection), pauses measured with ffmpeg silencedetect (quieter than -32 dB for at least 0.15 s). Turn detection is approximate and the transcriber drops many "uh"s, so filler counts are lower bounds.

## Numbers

| | Huberman (solo) | Money Stuff (2 hosts) | Lemonade Stand (3 hosts) | Ours, ep 001 |
|---|---|---|---|---|
| Words per minute, overall | 184 | 173 | 189 | **197** |
| Words per minute while talking | 209 | 200 | 223 | **241** |
| Pauses of 0.15 s or more, per minute | 22 | 24 | 23 | 30 |
| Median pause | 0.27 s | 0.27 s | 0.37 s | 0.34 s |
| Pauses of 1 s or more, per minute | 0.2 | 0.6 | 0.3 | about 0 |
| Gap at a speaker change (median) | n/a | 0.25 s | 0.24 s | 0.35 s plus |
| Gap within one speaker (median) | 0.27 s | 0.27 s | 0.38 s | n/a |
| Speaker changes per minute | n/a | 2.5 | 2.5 | 2.6 |
| Words per turn: median | n/a | 36 | 38 | 58 |
| Words per turn: 90th percentile | n/a | 156 | 212 | 155 |
| Turns of 8 words or fewer | n/a | 20% | 8% | 0% |
| Words per sentence: median | 22 | 10 | 14 | 11 |
| Questions per minute | 0.4 | 0.8 | 0.7 | 0.5 (including the 5 quiz questions) |

## What we learned

1. **We were the fastest.** At 1.2x, Kokoro talked faster than all three real shows (241 words a minute while talking vs 200 to 223). Real hosts sit at about 175 to 190 words a minute overall. Rendering at 1.0x when Heart lectures and 1.1x when Michael lectures (his voice is slower) brings both series to about 188 words a minute.
2. **Real hosts hand off fast.** The gap when the speaker changes (about a quarter second) is no longer than a normal mid-thought pause. Ours was slower than that, which made the dialogue feel staged.
3. **Turn length is lopsided, not uniform.** The typical turn is about 35 to 40 words, but there is a long tail: one host runs 150 to 200+ words while explaining, and the other drops in short reactions. A fifth of Money Stuff's turns are 8 words or fewer. Ours had no short turns at all and longer typical turns (median 58 words).
4. **Long pauses are rare and deliberate.** Pauses of a second or more happen less than once a minute, usually after a point lands or before an answer.
5. **Sentence length depends on the job.** Huberman's teaching sentences are long (median 22 words: a term, its plain meaning, and why it matters in one breath). Conversational shows are short (10 to 14). Ours (11) suits the conversation, but the lecturer can afford longer explaining sentences.

## Communication style, by show

**Huberman (how the lecturer teaches)**
- Signposts and makes promises: tells you what is coming and what he will not do ("I'm not going to just list brain areas; I'll tell you what each one does").
- Names a term, then glosses it immediately in plain words ("dorsal means up, lateral means to the side"), then says why it matters to you.
- Uses an everyday contrast to make a mechanism click (a racing heart while running uphill is fine; the same heart rate while sitting still is alarming).
- Talks to the listener as "you" and "your brain."
- Groups ideas into a named set ("a triad of three areas working together") and comes back to it.
- Starts many sentences with "So," as a spoken connective.

**Money Stuff (how two hosts talk)**
- Two smart friends, not an interviewer and a guest. Dry, deadpan humor that comes from true absurd details in the material, not from jokes about themselves.
- Explains through one vivid, concrete story rather than a list (Buffett's cube of gold; the call to buy Bank of America from the bathtub).
- The second host pushes back in one line ("Okay, but he can't be held responsible for the next thirty years") or finishes the thought ("and because the price was so low, that puff is pure profit").
- Hedges honestly where the evidence is mixed ("I think," "it's too early to tell").

**Lemonade Stand (how a story segment flows)**
- One host brings the story and walks it in order: the setup, how the machine works (the rules and the numbers), what happened, why, and the bigger pattern.
- The others ask the "why did he think that would work?" question, which pushes the explanation one level deeper.
- Short tangents, then "Anyway," and back on track. Self-corrections and "oh, one more thing" asides sound natural.
- Admits uncertainty plainly ("I don't know if that'll happen").

The rules these turn into are in CLAUDE.md, under "Pacing and delivery."
