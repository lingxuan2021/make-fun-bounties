#!/usr/bin/env python3
import pathlib
TEXT = "I am putting my money on AI stocks: one year out, their earnings will beat Bitcoin's mood swings."
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
