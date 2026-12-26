"""One Percent, One Last Line.

A single dramatic, funny final line from a smartphone clinging to
1 percent battery, written to /output/entry.txt.

Comic timing: the setup is the phone's heroic forty-minute stand at
1%, the turn is what the owner spent it on, and the punch lands last
in two deadpan words, "No regrets."
"""

import os

LINE = (
    "I held 1% for forty minutes, and you spent my last breath on a "
    "video of a capybara in a bathtub. No regrets."
)

# The sealed gate accepts only UTF-8 text of 1 to 159 characters.
assert 1 <= len(LINE) <= 159, f"entry line is {len(LINE)} characters"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
