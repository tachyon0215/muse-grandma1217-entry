"""Explain a modern job to grandma in one line.

Picked from eight candidates scored against the judge brief (see
SELECTION.md): a chatbot trainer as the teacher of a very fast
parrot — an image grandma already owns, and literally what the
job is.
"""

import os

# Revision pass: "everything it heard online" was accurate but flat.
# "The rudest thing it heard online" is the specific detail that
# makes grandma laugh, and it is still exactly what the job prevents.
TEXT = (
    "Grandma, I train chatbots: I teach a very fast parrot to answer "
    "customers politely instead of repeating the rudest thing it heard "
    "online."
)

assert 1 <= len(TEXT) <= 200
assert len(TEXT.split()) <= 25


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
