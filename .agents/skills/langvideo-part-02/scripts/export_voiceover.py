#!/usr/bin/env python3
"""Export the spoken fields of a LangVideo shot plan as UTF-8 text."""

import argparse
import json
from pathlib import Path


def get_records(plan, field):
    if not isinstance(plan, dict) or not isinstance(plan.get(field), list):
        raise ValueError(f"{field} must be a JSON array")
    records = plan[field]
    if any(not isinstance(record, dict) for record in records):
        raise ValueError(f"{field} must contain JSON objects")
    return records


def extract_voiceover(plan):
    paragraphs = []
    for index, shot in enumerate(get_records(plan, "shots")):
        voice = shot.get("voice")
        if not isinstance(voice, str):
            raise ValueError(f"shots[{index}].voice must be a string")
        if voice.strip():
            paragraphs.append(voice.strip("\r\n"))
    if not paragraphs:
        raise ValueError("The shot plan has no spoken text")
    return "\n\n".join(paragraphs) + "\n"


def verify_captions(plan, voiceover):
    caption_parts = []
    for index, cue in enumerate(get_records(plan, "cues")):
        caption = cue.get("text")
        if isinstance(caption, str):
            caption_parts.append(caption)
            continue
        lines = cue.get("lines")
        if not isinstance(lines, list) or any(not isinstance(line, str) for line in lines):
            raise ValueError(f"cues[{index}] must have text or an array of lines")
        caption_parts.extend(lines)

    if "".join("".join(caption_parts).split()) != "".join(voiceover.split()):
        raise ValueError("The caption text differs from the spoken text")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path, help="JSON plan with shots[].voice")
    parser.add_argument("output", type=Path, help="new UTF-8 text file")
    parser.add_argument("--check-captions", action="store_true", help="compare captions with spoken text, ignoring layout whitespace")
    args = parser.parse_args()

    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8-sig"))
        voiceover = extract_voiceover(plan)
        if args.check_captions:
            verify_captions(plan, voiceover)
        with args.output.open("x", encoding="utf-8", newline="\n") as target:
            target.write(voiceover)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
