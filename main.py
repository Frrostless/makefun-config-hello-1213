import os

# 400-line config excuse entry: writes one excuse line to entry.txt.

ENTRY = "380 of those lines are comments explaining why we don't delete the other 20, which nobody fully understands anymore."

assert 1 <= len(ENTRY) <= 280, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
