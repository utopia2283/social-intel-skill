#!/usr/bin/env python3
"""X search through Grok on this VM, with retry on preamble-only replies.

Grok sometimes answers the first attempt with preamble only ("I will search
...") and no results. This wrapper retries with a more direct phrasing and
saves the raw output to a file.

Usage:
    python3 x_search.py "query text" [--out DIR] [--tries 3] [--timeout 180]

Output: prints the result to stdout, saves raw text to OUT/x-<slug>-<ts>.md.
Exit 0 on usable output, 1 when every attempt came back empty or preamble.
"""

import argparse
import os
import re
import subprocess
import sys
import time
from datetime import datetime

GROK = os.path.expanduser("~/.grok/bin/grok")

# Phrases that mark a preamble-only reply with no real results.
PREAMBLE_MARKERS = [
    "i'll search",
    "i will search",
    "let me search",
    "searching for",
    "i'll look",
    "i will look",
    "give me a moment",
]

MIN_USEFUL_CHARS = 400


def slugify(text):
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:48] or "query"


def looks_preamble_only(text):
    body = text.strip()
    if len(body) < MIN_USEFUL_CHARS:
        return True
    low = body.lower()
    if "http" not in low and "x.com" not in low and "twitter" not in low:
        for marker in PREAMBLE_MARKERS:
            if marker in low[:400]:
                return True
    return False


def run_grok(prompt, timeout):
    proc = subprocess.run(
        [GROK, "-p", prompt],
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    return (proc.stdout or "") + (proc.stderr or "")


def main():
    parser = argparse.ArgumentParser(description="Grok X search with retry.")
    parser.add_argument("query")
    parser.add_argument("--out", default=".")
    parser.add_argument("--tries", type=int, default=3)
    parser.add_argument("--timeout", type=int, default=180)
    args = parser.parse_args()

    attempts = [
        args.query,
        "Search X for recent posts about: " + args.query
        + ". List the posts with author, date and link.",
        "X search, give concrete results with links, no preamble: " + args.query,
    ]

    best = ""
    for i in range(min(args.tries, len(attempts))):
        prompt = attempts[i]
        try:
            out = run_grok(prompt, args.timeout)
        except subprocess.TimeoutExpired:
            print(f"Attempt {i + 1}: timed out after {args.timeout}s", file=sys.stderr)
            continue
        except FileNotFoundError:
            print(f"Grok binary not found at {GROK}", file=sys.stderr)
            return 1
        if not looks_preamble_only(out):
            best = out
            break
        print(f"Attempt {i + 1}: preamble-only, retrying...", file=sys.stderr)
        best = out
        time.sleep(5)

    if not best.strip():
        print("No output from Grok on any attempt.", file=sys.stderr)
        return 1

    os.makedirs(args.out, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    path = os.path.join(args.out, f"x-{slugify(args.query)}-{ts}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"# X search: {args.query}\n\n")
        f.write(f"Fetched: {datetime.now().isoformat(timespec='seconds')}\n\n")
        f.write(best)
    print(best)
    print(f"\n[Saved raw output to {path}]", file=sys.stderr)
    if looks_preamble_only(best):
        print("Warning: final output still looks preamble-only.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
