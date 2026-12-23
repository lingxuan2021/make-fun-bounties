#!/usr/bin/env python3
import pathlib
TEXT = 'Sorry, I stopped between floors to finally read the inspection certificate everyone keeps staring at.'
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
