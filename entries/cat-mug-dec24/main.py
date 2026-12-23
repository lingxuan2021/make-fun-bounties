#!/usr/bin/env python3
import pathlib
TEXT = 'The mug fell out of respect; the cat merely witnessed gravity doing its job.'
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
