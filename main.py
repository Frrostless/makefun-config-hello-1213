import os

# 400-line config excuse entry: writes one excuse line to entry.txt.
# Final version (v6, auditor-ratchet premise).

ENTRY = "Our auditor Priya approved 1 line in 2019 and rejected 399; legal kept all 400 and told me, 'Rejection is documentation.'"

assert 1 <= len(ENTRY) <= 280, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
