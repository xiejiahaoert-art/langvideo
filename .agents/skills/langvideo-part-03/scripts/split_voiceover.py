#!/usr/bin/env python3
"""Split a UTF-8 voiceover into numbered chat sections at natural pauses."""

import argparse
from pathlib import Path
import re


PAUSE = re.compile(
    r'(?P<title>《[^《》\n]+》)'
    r'|(?P<line>\n(?:[^\S\n]*\n)*)'
    r'|(?P<sentence>(?:[。！？]+|…{2,})[」』”’）】》"]*|[.!?]+[」』”’）】》"]*(?=\s|$))'
)


def breakpoints(text, target):
    # Each point stores its text offset, cumulative character count and cut cost.
    points = [(0, 0, 0)]
    sentence_cost = (target // 12) ** 2
    for match in PAUSE.finditer(text):
        if match.lastgroup == "title":
            continue

        penalty = sentence_cost
        if match.lastgroup == "line":
            penalty = sentence_cost // 2
            if match.group().count("\n") > 1:
                penalty = 0

        previous_offset, previous_count, previous_penalty = points[-1]
        count = previous_count + sum(not char.isspace() for char in text[previous_offset:match.end()])
        if count == previous_count:
            points[-1] = (match.end(), count, min(penalty, previous_penalty))
        else:
            points.append((match.end(), count, penalty))

    previous_offset, previous_count, _ = points[-1]
    count = previous_count + sum(not char.isspace() for char in text[previous_offset:])
    if count == previous_count:
        points[-1] = (len(text), count, 0)
    else:
        points.append((len(text), count, 0))
    return points


def split_voiceover(text, target=450):
    text = text.strip()
    if not text:
        raise ValueError("The voiceover is empty")
    if target < 1:
        raise ValueError("The target must be a positive integer")

    points = breakpoints(text, target)
    soft_limit = target + target // 8
    scores = [0]
    previous = [None]
    for end in range(1, len(points)):
        _, end_count, penalty = points[end]
        best_score = float("inf")
        best_start = end - 1
        for start in range(end - 1, -1, -1):
            length = end_count - points[start][1]
            # Keep a long sentence intact when it has no closer cut point.
            if length > soft_limit and start < end - 1:
                break
            score = scores[start] + (length - target) ** 2 + penalty
            if score < best_score:
                best_score = score
                best_start = start
        scores.append(best_score)
        previous.append(best_start)

    chunks = []
    end = len(points) - 1
    while end > 0:
        start = previous[end]
        chunks.append(text[points[start][0]:points[end][0]].strip())
        end = start
    return chunks[::-1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("voiceover", type=Path, help="UTF-8 file containing spoken text")
    parser.add_argument("--target", type=int, default=450, help="characters per section, excluding whitespace")
    args = parser.parse_args()

    try:
        chunks = split_voiceover(args.voiceover.read_text(encoding="utf-8-sig"), args.target)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")

    print("\n\n".join(f"### 第 {number} 段\n\n{chunk}" for number, chunk in enumerate(chunks, 1)))


if __name__ == "__main__":
    main()
