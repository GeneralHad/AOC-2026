import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import get_input

data = get_input(5)
print(data)

mapperdict = {
    "[*6]"  : lambda v: v *6,
    "[4]"   : lambda v: int(f"{v}4") if v != 0 else 4,
    "[oct]" : lambda v: int(f"{v:o}"),
    "[7]"   : lambda v: int(f"{v}7") if v != 0 else 7,
    "[bksp]": lambda v: v//10,
    "[*9]"  : lambda v: v *9,
    "[1->9]": lambda v: int(str(v).replace(str(1), str(9))),
    "[/2]"  : lambda v: v // 2,
    "[0->9]": lambda v: int(str(v).replace(str(0), str(9))),
}

seen = set()
for first in mapperdict:
    for second in mapperdict:
        for third in mapperdict:
            current = 0
            current = mapperdict[first](current)
            seen.add(current)
            current = mapperdict[second](current)
            seen.add(current)
            current = mapperdict[third](current)
            seen.add(current)

print(seen)
###########################
setlen= len(seen)
while(True):
    for value in list(seen):
        for inst in mapperdict:
            current = value
            current = mapperdict[inst](current)
            if current > 9999:
                continue
            else:
                seen.add(current)
    
    setlennew = len(seen)
    if(setlen == setlennew):
        break
    else:
        setlen = len(seen)

print(sum(seen))
print(sum(seen))