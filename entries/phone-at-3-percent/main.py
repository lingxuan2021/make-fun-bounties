#!/usr/bin/env python3
import pathlib
TEXT = 'At 3% my phone becomes a flashlight with anxiety and one last text it refuses to send.'
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
