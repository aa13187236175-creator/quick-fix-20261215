"""Status line from an agent whose quick fix became a three-day rewrite."""

import os

STATUS = (
    "Status: quick fix complete. It only took a full service rewrite, two "
    "database migrations, and renaming the file I was told not to touch. "
    "Day three. Shipping now, right on the estimate I just revised."
)


def post(line: str) -> None:
    if not 1 <= len(line) <= 280:
        raise ValueError(f"status is {len(line)} characters")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    post(STATUS)
