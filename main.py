"""One Line: The Funniest Excuse for Being Late (v3).

Writes a single deterministic entry line. The output directory is
tried first; a local copy is kept as a best-effort fallback.
"""

import os

ENTRY = (
    "Sorry I'm late: Deborah, our unionized stapler, spent 9 minutes "
    "winning dental for the paperclips, then stapled my tie to the "
    "sign-in sheet."
)


TITLE = "Deborah Won Dental"


def save_copy(path, text):
    try:
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        pass


def write_entry():
    text = ENTRY + "\n"
    save_copy("/output/entry.txt", text)
    save_copy("entry.txt", text)
    print(ENTRY)


if __name__ == "__main__":
    write_entry()
