import os

# 400-line config excuse entry: writes one excuse line to entry.txt.
# Final version (v7, consent-memory premise): the extra lines remember
# a named user's refusal six months on, so the apparent bloat reads
# as respect for that refusal rather than engineering overhead.

ENTRY = (
    "One line prints hello; 399 remember, Rosa, that six months ago "
    "you clicked \"never greet me again\"—that's not configuration, "
    "that's respect with a database."
)


def validate(entry):
    """Check the entry stays a single short line within the cap."""
    assert 1 <= len(entry) <= 280, len(entry)
    assert "\n" not in entry
    assert entry == entry.strip()
    return entry


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(validate(ENTRY))


if __name__ == "__main__":
    main()
