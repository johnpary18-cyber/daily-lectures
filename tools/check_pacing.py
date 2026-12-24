"""Review a Daily Lecture draft or its finished render. No speech service required."""

import argparse
import json
from pathlib import Path
import re
from statistics import median
import subprocess

WORD = re.compile(r"\b\w+(?:[-'.,’]\w+)*")
TAG = re.compile(r"^\[([AB])\]\s*")
NUMBERS = ("one", "two", "three", "four", "five")


def count(text):
    return len(WORD.findall(text))


def parse(text):
    """Mirror render.py. Only an actual change of speaker starts a new turn."""
    paragraphs = []
    speaker = "A"
    for line, raw in enumerate(text.split("\n\n")):
        p = raw.strip()
        if not p:
            continue
        if p.lower() == "[beat]":
            paragraphs.append(("-", "", line + 1))
            continue
        tag = TAG.match(p)
        if tag:
            speaker, p = tag[1], p[tag.end() :].strip()
        if p:
            paragraphs.append((speaker, p, line + 1))
    return paragraphs


def split_quiz(paragraphs):
    spoken = [(i, p) for i, p in enumerate(paragraphs) if p[0] != "-"]
    # Episode 001 has a brief sign-off after the quiz.
    if spoken and spoken[-1][1][0] == "B" and count(spoken[-1][1][1]) <= 8:
        spoken.pop()
    if len(spoken) >= 5 and all(
        speaker == "A" and re.match(rf"^(?:question\s+)?{num}\b", p, re.I)
        for num, (_, (speaker, p, _)) in zip(NUMBERS, spoken[-5:])
    ):
        return paragraphs[: spoken[-5][0]], True
    return paragraphs, False


def turns(body):
    result = []
    for s, p, index in body:
        if s == "-":
            continue
        if result and result[-1][0] == s:
            result[-1][1] += " " + p
        else:
            result.append([s, p, index])
    return result


def duration(path):
    result = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "json",
            str(path),
        ]
    )
    return float(json.loads(result)["format"]["duration"]) / 60


def report(text, minutes=None, excerpt=False):
    paras = parse(text)
    body, found = (paras, False) if excerpt else split_quiz(paras)
    dialogue = turns(body)
    sizes = [count(p) for _, p, _ in dialogue]
    if not sum(sizes):
        raise ValueError("No dialogue found")
    total = sum(count(p) for _, p, _ in paras)
    n = len(dialogue)
    share = sum(count(p) for s, p, _ in dialogue if s == "A") / sum(sizes)
    short = sum(k <= 8 for k in sizes) / n
    beats = sum(s == "-" for s, _, _ in body)
    questions = sum(p.count("?") for _, p, _ in dialogue)
    rate = total / minutes if minutes else 176  # Median of the first eleven renders.
    if minutes:
        print(
            f"{total} words | {minutes:.2f} min measured | {rate:.0f} script words/min"
        )
    else:
        print(f"{total} words | {total / rate:.2f} min estimated at {rate} words/min")
    if not excerpt:
        print(
            "Quiz excluded from dialogue stats."
            if found
            else "Review quiz format. Expected five final A paragraphs starting with Question one through Question five. Stats include all text."
        )
    print(
        f"{n} turns | A {share:.0%} | median {median(sizes):g} words | "
        f"{short:.0%} up to 8 words | {beats} beats | {questions} question marks"
    )
    first_b = next((i for i, t in enumerate(dialogue) if t[0] == "B"), n)
    if first_b == n:
        print("Review missing co-host.")
    else:
        print(
            f"First B after {sum(sizes[:first_b])} words | {dialogue[first_b][1][:100]}"
        )
    # Two-minute windows are a script-density proxy, not audio timestamps.
    buckets = [0] * (sum(sizes) // 370 + 1)
    position = 0
    for i, (s, p, index) in enumerate(dialogue):
        if i:
            buckets[position // 370] += 1
        position += sizes[i]
        if sizes[i] > 220:
            print(f"Review paragraph {index} | {sizes[i]} words by {s} | {p[:65]}")
    if position % 370 == 0 and not buckets[-1]:
        buckets.pop()
    print("Speaker changes per 370 words (last may be partial) |", *buckets)
    for i, (s, _, index) in enumerate(paras):
        if s == "-" and (not i or i == len(paras) - 1 or paras[i - 1][0] == "-"):
            print(f"Review misplaced beat in paragraph {index}")
    if not excerpt:
        if minutes and (not 18 <= minutes <= 22 or not 175 <= round(rate) <= 195):
            print(
                "Review runtime and pace. Check technical passages before adjusting speed."
            )
        if not 0.65 <= share <= 0.82:
            print("Review balance. Give B a real inference while A carries the lesson.")
        if len(buckets) >= 4 and max(buckets[:-1]) - min(buckets[:-1]) <= 2:
            print(
                "Review uniform handoffs. Allow a sustained explanation and a faster exchange."
            )
    print(
        "Listen for the prediction, the causal step, and what changes when one assumption breaks."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", type=Path)
    parser.add_argument("--audio", type=Path, help="matching file to time via ffprobe")
    parser.add_argument(
        "--excerpt", action="store_true", help="skip full-episode and quiz checks"
    )
    args = parser.parse_args()
    try:
        report(
            args.script.read_text(),
            duration(args.audio) if args.audio else None,
            args.excerpt,
        )
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
