#!/usr/bin/env python3
import pathlib
TEXT = '[SUBJECT] in [SETTING], [ACTION], [MOOD] mood, [LIGHT] light, [COLORS] palette, [STYLE], sharp focus, no text\nForces one clear focal subject with a named light source, so the image never comes out muddy or text-covered.'
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
