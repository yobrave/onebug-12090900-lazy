"""Lazy one-liner for bounty u-pad1221-the-funniest-lazy-one-liner-f1153ad7."""

import json
import os
import pathlib


def squeeze(path):
    return " ".join(path.read_text(encoding="utf-8").split())


def gated(line, cap=200):
    if len(line.strip()) == 0 or len(line) > cap:
        raise SystemExit(f"gate fail: blank or over {cap} chars")
    return line


def settle(line):
    lounge = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    lounge.mkdir(parents=True, exist_ok=True)
    (lounge / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return lounge


here = pathlib.Path(__file__).resolve().parent
line = gated(squeeze(here / "entry.txt"))
lounge = settle(line)
print(json.dumps({"lounge": str(lounge), "chars": len(line), "line": line}))
