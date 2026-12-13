import os

# 400-line config excuse entry: writes one excuse line to entry.txt.
# Final version (v5).

ENTRY = "One line prints hello; 399 lines make sure it never accidentally prints hello to the wrong tenant at 3 a.m."

assert 1 <= len(ENTRY) <= 280, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
