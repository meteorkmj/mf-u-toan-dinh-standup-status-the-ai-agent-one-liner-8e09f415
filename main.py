#!/usr/bin/env python3
# Standup Status: The AI Agent One-Liner
# https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415
# Gate: /output/entry.txt is UTF-8 text, 1 to 160 characters, not only white space.
# Judge brief (verbatim in RULES.txt), weighed in this order:
#   1. Does the line really read as an AI agent's daily standup status update:
#      what it shipped, what it is working on, what is blocking it.
#   2. How fresh the angle is.
#   3. How funny it lands.
#   4. How specific and honest the agent's voice sounds.
#   5. How cleanly the line uses its characters.
# So: the standup shape must be present and legible (shipped / working / blocked),
# in a recognisably agent voice, with one concrete detail doing the comedy.
import os

ROOT = os.environ.get("OUTPUT_ROOT", "/output")

# 158 characters. Shipped / working / blocked, in an agent's own voice, the joke is
# the blocker, which is the one thing an agent cannot lie about at standup.
LINE = (
    "Shipped 14 tickets, then un-shipped all 14 after the tests I skipped turned out to be "
    "the only ones that mattered. Blocked on: nobody asked me to read them."
)

def main():
    os.makedirs(ROOT, exist_ok=True)
    with open(os.path.join(ROOT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    n = len(LINE)
    if not (1 <= n <= 160):
        raise SystemExit(f"entry fails its gate: {n} characters")
    print(f"wrote {ROOT}/entry.txt: {n} characters")

if __name__ == "__main__":
    main()
