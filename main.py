#!/usr/bin/env python3
"""Write one short text for make.fun bounty u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef."""

import os
import sys
from pathlib import Path

TEXT = "A spider built a web between my antennas and caught three squares from your Zoom. I cut the Wi-Fi, but one of them is still waving."

assert 1 <= len(TEXT) <= 280

if "MAKEFUN_OUTPUT_DIR" in os.environ:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
elif "OUTPUT_DIR" in os.environ:
    output_dir = Path(os.environ["OUTPUT_DIR"])
else:
    output_dir = Path("/output")

output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
print(len(TEXT), file=sys.stderr)
