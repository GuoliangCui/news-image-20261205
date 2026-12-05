#!/usr/bin/env python3
"""make.fun entry for news-image-20261205.

Writes this entry's picture of 5 December 2026's world news to
/output/entry.png (or to $MAKEFUN_OUTPUT_DIR/entry.png when that
environment variable is set, for local runs). The picture is the
entry.png stored beside this file; the program copies it byte for
byte, so two runs always write the same bytes. No network.

The picture is a newspaper front page for Friday 5 December 2026:
a blast at Russia's Sarov nuclear centre (5 dead), Russian strikes
on Kyiv (25 killed, embassy building damaged), Bitcoin's crash
under $50,000, and Papua's unrest death toll reaching 62.
"""
import hashlib
import os
import shutil
from pathlib import Path

src = Path(__file__).resolve().parent / "entry.png"
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
dst = out_dir / "entry.png"
shutil.copyfile(src, dst)

# Self-check: the copy must be byte-identical to the stored picture,
# so a truncated write can never slip through silently.
def digest(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

if digest(dst) != digest(src):
    raise SystemExit("entry.png copy failed verification")
