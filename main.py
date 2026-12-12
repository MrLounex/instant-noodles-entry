"""★★☆☆☆ Third packet this week, boiled at 2:07 a.m. in the unwashed mug,
essay due at nine — I came with seasoning, instructions and an expiry
date. You ignore all three.

One Yelp-style line in the packet's own voice, star rating included,
under the 199-character gate: the review above is the whole entry, so
writing it out stays deliberately boring and the joke does the work.
"""

from os import environ, makedirs
from os.path import join

LINE = (
    "★★☆☆☆ Third packet this week, boiled at 2:07 a.m. in the unwashed "
    "mug, essay due at nine — I came with seasoning, instructions and "
    "an expiry date. You ignore all three."
)
MAX_CHARS = 199


def emit():
    # Guard the gate locally: a line outside 1-199 chars, or one that is
    # only whitespace, is never judged at all.
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip() or "\n" in LINE:
        raise ValueError(f"line is {len(LINE)} chars, cap is {MAX_CHARS}")
    target_dir = environ.get("OUTPUT_DIR", "/output")
    makedirs(target_dir, exist_ok=True)
    with open(join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    emit()
