"""An excuse for forgetting a birthday, filed under 'done'.

The failure is not forgetting -- the calendar did its job. It is the
nod: that small, responsible-looking nod which the brain quietly
files as the completed task. One line, inside the 200-character cap.
"""

import os

CAP = 200

EXCUSE = (
    "My calendar reminded me, I nodded like a responsible adult, "
    "and my brain filed that nod as the completed task. "
    "Happy belated birthday."
)


def checked_excuse():
    line = EXCUSE.strip()
    if "\n" in line:
        raise ValueError("the excuse must stay on one line")
    if not 1 <= len(line) <= CAP:
        raise ValueError(f"{len(line)} characters breaks the {CAP} cap")
    return line


def entry_path():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.environ.get(name)
        if folder:
            return os.path.join(folder, "entry.txt")
    return "/output/entry.txt"


def main():
    target = entry_path()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(checked_excuse() + "\n")


if __name__ == "__main__":
    main()
