import os

# 400-line config excuse entry: writes one excuse line to entry.txt.

ENTRY = "We A/B test the greeting: 5% of users get \"hi\" and the config holds the other 95% hostage."

assert 1 <= len(ENTRY) <= 280, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
