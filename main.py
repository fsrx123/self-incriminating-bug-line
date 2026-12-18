"""Entry for make.fun bounty: Self-Incriminating Bug Lines.

One funny line written as the subject of a software bug report in which
the reporter is obviously at fault.
"""

import os

LINE = "[BUG] Backup failed because I renamed prod to prod_old_DO_NOT_USE and used it"


def main():
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 chars"
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    os.chmod(output_path, 0o644)
    print(LINE)
    print(f"Wrote {len(LINE)} chars to {output_path}")


if __name__ == "__main__":
    main()
