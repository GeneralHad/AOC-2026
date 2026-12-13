import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import get_input

data = get_input(3)


trees = set()
row_trees = []
for r, line in enumerate(data.splitlines()):
    row_trees.append([])
    for c, ch in enumerate(line):
        if ch == '#':
            trees.add((r,c))
            row_trees[r].append(c)
# prep work done. now were working
sum = 0 
for r, cols in enumerate(row_trees):
    for i in range(len(cols)):
        for j in range((i+1),len(cols)):
            distance = cols[j] - cols[i]
            if((r+distance, cols[i]) in trees and (r+distance, cols[j]) in trees): 
                sum +=1

print(sum)

#--------------------------------

count = 0
for (ra, ca) in trees:
    for (rb, cb) in trees:
        if (ra, ca) == (rb, cb):
            continue               
        dr, dc = rb - ra, cb - ca    
        tr, tc = dc, -dr            
        C = (rb + tr, cb + tc)
        D = (ra + tr, ca + tc)
        if C in trees and D in trees:
            count += 1
##lmao needed that weil ich alle lang laufe, the amount of math sketches i did is too damn high
print(count // 4)