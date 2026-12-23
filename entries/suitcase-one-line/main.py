#!/usr/bin/env python3
import pathlib
TEXT = 'I left home as luggage and came back as a souvenir shop with a broken zipper and sand in places sand should never be.'
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
