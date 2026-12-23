#!/usr/bin/env python3
import pathlib
TEXT = "Reply 'per my last message', react to your own text, then leave mid-typing-indicator."
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
