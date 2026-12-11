#!/usr/bin/env python3
"""Run a multi-angle X sweep for one topic through x_search.py.

Usage:
    python3 sweep.py "topic" [--out DIR] [--angles "a;b;c"]

Default angles: the topic as-is, plus open source, tutorial/experience and
latest-news variants. Each angle runs Grok X search and saves raw output.
Prints the list of files created. Exit 0 when at least one angle returned
usable output.
"""

import argparse
import os
import subprocess
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
X_SEARCH = os.path.join(HERE, "x_search.py")


def default_angles(topic):
    return [
        topic,
        topic + " 開源 GitHub",
        topic + " 教程 使用心得",
        topic + " 最新",
    ]


def main():
    parser = argparse.ArgumentParser(description="Multi-angle X sweep.")
    parser.add_argument("topic")
    parser.add_argument("--out", default=None)
    parser.add_argument("--angles", default=None)
    args = parser.parse_args()

    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    out = args.out or os.path.join(".", f"sweep-{ts}")
    os.makedirs(out, exist_ok=True)

    if args.angles:
        angles = [a.strip() for a in args.angles.split(";") if a.strip()]
    else:
        angles = default_angles(args.topic)

    ok = 0
    files = []
    for angle in angles:
        print(f"=== Angle: {angle} ===", flush=True)
        proc = subprocess.run(
            [sys.executable, X_SEARCH, angle, "--out", out, "--tries", "3"],
            capture_output=True,
            text=True,
            timeout=900,
        )
        if proc.stdout.strip():
            print(proc.stdout[:2000])
        if proc.stderr.strip():
            print(proc.stderr, file=sys.stderr)
        if proc.returncode == 0:
            ok += 1
        for name in sorted(os.listdir(out)):
            if name.endswith(".md") and name not in files:
                files.append(name)

    print(f"\nAngles usable: {ok}/{len(angles)}")
    print("Files:")
    for name in files:
        print(f"  {os.path.join(out, name)}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
