#!/usr/bin/env python3
import pathlib
TEXT = 'Traffic was fine; my alarm clock and I are in couples therapy.'
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
