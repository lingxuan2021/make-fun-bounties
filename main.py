#!/usr/bin/env python3
import pathlib
TEXT = 'I am at 3%: I have one text left in me, and I am spending it on dramatic silence.'
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
