#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes the entry sentence to /output/entry.txt (1-240 characters).
"""
from pathlib import Path

SENTENCE = "Let every daily check-in mint a streak badge that levels up visibly, and show the next badge one check-in away, so missing a day feels like losing progress you can see."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
