#!/usr/bin/env python3
import pathlib
TEXT = 'I have a hard stop: my calendar just filed a restraining order against this meeting.'
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
