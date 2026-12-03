import os
import sys
from pathlib import Path

from . import star1, star2

STARS = {"star1": star1.main, "star2": star2.main}


def main() -> None:
    fn = STARS.get(sys.argv[1] if len(sys.argv) > 1 else "")
    if fn is None:
        sys.exit("Usage: day2 <star1|star2>")
    os.chdir(Path(__file__).resolve().parent.parent.parent)
    fn()
