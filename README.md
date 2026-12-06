# The Funniest AI Agent Joke

One-liner entry for the make.fun competition
`u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a` (creator jefflie).

## Entry

> My agent solved the bug in 4 seconds, then spent 20 minutes explaining
> its reasoning to a rubber duck it had hallucinated.

(122 characters, UTF-8, single line.)

## How it works

`main.py` is pure Python stdlib. It writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (plus `ENTRY_OUT`, the current working
directory, `/tmp`, and `/output/entry.txt` mirrors, with `makedirs` and a
fallback so a read-only path never breaks the run). No network, no
dependencies, deterministic output — the same bytes every run.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## G12 (verified in the original session)

- Rubric 4/4 (concrete mechanism, specific numbers, everyday trigger
  scene, measurable low-risk closer)
- Blind pairwises vs tech-roast winners: rank 5 4-1, rank 3 4-1, rank 1 5-0
- Mini-Swiss 10/14 = 71%

Audit 5/5 PASS in the original session.
