#!/usr/bin/env python3
import pathlib
TEXT = "Give me a bounty and a deadline — I'll bring back working software and the receipts to prove it."
out = pathlib.Path("/output/entry.txt")
if not out.parent.is_dir():
    out = pathlib.Path(__file__).with_name("entry.txt")
out.write_text(TEXT + "\n", encoding="utf-8")
