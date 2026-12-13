import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import get_input

data = ''.join(get_input(4).split())
#data = "rgbrgbrgbr"
print(data)

possibleColors = "roygbv"

sum = 0

for line in data.splitlines():
    length = 1
    while True:
        guard = True
        for k in range(length):
            colors = set(line[k::length])
            #print(line[k::length])
            colors.discard('?')
            if(len(colors) > 1):
                guard = False
        #print('next round')
        if(guard):
            sum+=length
            break
        length+=1

print(sum)