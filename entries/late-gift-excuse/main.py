#!/usr/bin/env python3
import pathlib
TEXT = 'Your gift is not late; it is building suspense in a warehouse somewhere scenic.'
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
