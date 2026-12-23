#!/usr/bin/env python3
import pathlib
TEXT = 'Prod went down because Friday deploy met a config file nobody owned and everybody trusted.'
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
