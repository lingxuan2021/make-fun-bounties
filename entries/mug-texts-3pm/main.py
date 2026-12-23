#!/usr/bin/env python3
import pathlib
TEXT = 'u up? refill me. this is not a drill, it is a deadline.'
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
