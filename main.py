#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun entry.

Writes one single-sentence git commit message to /output/entry.txt.
Offline, deterministic: the same bytes on every run.
"""
import os

ENTRY = "fix: the no-Friday-deploy bot held Friday's release until Monday 9 a.m., then shipped it straight into the login rush"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of 1-200"
    assert "\n" not in text, "must be one sentence on one line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
