#!/usr/bin/env python3
import pathlib
TEXT = 'One year out: AI stocks win on earnings, Bitcoin wins on drama — I am holding both and sleeping fine.'
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
