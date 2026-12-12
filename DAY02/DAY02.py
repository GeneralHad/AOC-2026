import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import get_input
from collections import Counter

data = get_input(2)
#data = "rybryb"
print(data)
waypoints = "roygbv"
startpoint = 0
travel_distance = 0
for instruction in data:
    if instruction == '\n': 
        continue

    travel_distance += (waypoints.index(instruction) - startpoint - 1 ) % 6 + 1 
    startpoint = waypoints.index(instruction)


print (travel_distance)

#----------------------------------------------
count = Counter(data)
total_distance = 0
pos = 0
for c in "rvbgyo":
    n = count[c]
    if n == 0: 
        continue
    target = waypoints.index(c)
    total_distance += (target - pos - 1) % 6 + 1 
    total_distance += (n - 1) * 6
    pos = target

print(total_distance)