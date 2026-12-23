#!/usr/bin/env python3
import pathlib
TEXT = 'Out of office until January: emails will be answered in order of decreasing panic.'
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
