"""Write the one-line late-to-work excuse entry.

The line stays short enough to say to a manager in one breath.
"""

import os

ENTRY = (
    "Sorry, boss: my five alarms formed a union overnight "
    "and negotiated a 9:40 start."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
