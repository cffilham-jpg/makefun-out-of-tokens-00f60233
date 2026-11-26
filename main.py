"""Write the make.fun entry to the configured output directory."""

import os

# The missing final period is the item sold separately.
LINE = "Token limit: period sold separately"

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry:
    entry.write(LINE)
