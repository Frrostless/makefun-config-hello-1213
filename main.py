import os

# 400-line config excuse entry: writes one excuse line to entry.txt.

ENTRY = "I inherited 380 lines and added 20 to make the file round; round numbers pass review faster."

assert 1 <= len(ENTRY) <= 280, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
