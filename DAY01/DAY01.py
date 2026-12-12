import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from aoc import get_input
from collections import Counter

data = get_input(1)
lines = data.splitlines()

counts = Counter(lines)

most = counts.most_common(3)
least = counts.most_common()[-3:]
erg = int(most[0][0]) * int(most[1][0]) * int(most[2][0])
erg2 = int(least[0][0]) * int(least[1][0]) * int(least[2][0])
print(erg)
print(erg2)

