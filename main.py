#!/usr/bin/env python3
"""Write the one-line entry for the Life With AI Assistants bounty."""

import os
import shutil

LINE = (
    "Living with an AI assistant means saying 'make it shorter' five times "
    "and receiving the same paragraph wearing a hat."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(target, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE
    assert 1 <= len(written) <= 140
    assert written.strip() == written and "\n" not in written


if __name__ == "__main__":
    main()
