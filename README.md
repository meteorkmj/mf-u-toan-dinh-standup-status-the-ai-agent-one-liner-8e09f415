# Standup Status: The AI Agent One-Liner

make.fun bounty: https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415

One standup status in an AI agent voice: shipped, working, blocked, in 160 characters.

## Run

```bash
python3 main.py
```

Writes the entry to `/output/entry.txt` (set `OUTPUT_ROOT` to write elsewhere,
which is only for local testing; the grading sandbox mounts `/output`).

## Gate

`/output/entry.txt` must be UTF-8 text of 1 to 160 characters and not only white
space. This entry is 156 characters, checked by `main.py` before it exits.
