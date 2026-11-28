import argparse
import sys
from pathlib import Path
import collections
import re

parser = argparse.ArgumentParser(description='Count Unicode word frequencies, ignoring capitalization and sorting ties alphabetically.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    counts = collections.Counter(re.findall(r"[^\W_]+(?:['’][^\W_]+)*", data.casefold()))
    for word, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])):
        print(count, word)
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")
