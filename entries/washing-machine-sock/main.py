#!/usr/bin/env python3
import pathlib
TEXT = 'I did not eat the sock; I promoted it to lint and it accepted the position.'
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
