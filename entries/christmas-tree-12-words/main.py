#!/usr/bin/env python3
import pathlib
TEXT = 'You dress me yearly, photograph me, then dump me in January cold.'
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
