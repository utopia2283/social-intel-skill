#!/usr/bin/env python3
"""Dedupe sources across raw research notes.

Scans every .md file in a directory, extracts URLs, normalises them
(strips tracking parameters and trailing punctuation), counts how many
files mention each one, and groups them by domain.

Usage:
    python3 dedupe.py RAW_DIR [--out sources.md]

Output: a markdown file with one section per domain, each URL listed once
with its mention count. Prints a one-line summary to stdout.
"""

import argparse
import os
import re
import sys
from collections import Counter, defaultdict
from urllib.parse import urlparse, parse_qsl, urlencode, urlunparse

URL_RE = re.compile(r"https?://[^\s\)\]>\"'，。；]+")
TRACKING_PARAMS = {
    "utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content",
    "utm_id", "fbclid", "gclid", "mc_cid", "mc_eid", "si", "spm",
}


def normalise(url):
    url = url.rstrip(".,;:!?)]}'\"")
    try:
        parts = urlparse(url)
        kept = [(k, v) for k, v in parse_qsl(parts.query) if k not in TRACKING_PARAMS]
        query = urlencode(kept)
        return urlunparse((parts.scheme, parts.netloc.lower(), parts.path, "", query, ""))
    except Exception:
        return url


def main():
    parser = argparse.ArgumentParser(description="Dedupe URLs across raw notes.")
    parser.add_argument("raw_dir")
    parser.add_argument("--out", default="sources.md")
    args = parser.parse_args()

    counts = Counter()
    per_file = defaultdict(set)
    for name in sorted(os.listdir(args.raw_dir)):
        if not name.endswith(".md"):
            continue
        path = os.path.join(args.raw_dir, name)
        try:
            text = open(path, encoding="utf-8").read()
        except (OSError, UnicodeDecodeError):
            continue
        for raw in URL_RE.findall(text):
            url = normalise(raw)
            if len(url) < 12:
                continue
            counts[url] += 1
            per_file[url].add(name)

    by_domain = defaultdict(list)
    for url, count in counts.most_common():
        domain = urlparse(url).netloc or "unknown"
        by_domain[domain].append((url, count, sorted(per_file[url])))

    lines = ["# Sources (deduped)\n"]
    total = len(counts)
    lines.append(f"Unique URLs: {total}, across {len(by_domain)} domains.\n")
    for domain in sorted(by_domain):
        lines.append(f"## {domain}\n")
        for url, count, files in by_domain[domain]:
            lines.append(f"- {url} (x{count})")
        lines.append("")
    with open(args.out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"{total} unique URLs across {len(by_domain)} domains -> {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
