import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import get_input
from collections import Counter
data = get_input(7)
import numpy as np
# data = """A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B
# """
# print(data)

def parse_data(data):
    splitted_lines = [x.split() for x in data.splitlines()]
    return splitted_lines

cached_coords = {}
dict_list = {}

def transform_to_dict(data,dict_list):
    #fuck healthchecks
    for line in data:
        key = line[0]
        value = []
        match line:
            case items if 'is' in items and 'at' in items:
                value.append('coord')
                x,y = map(int, line[3].split(','))
                value.append((x,y))
            case items if 'is' in items and 'from' in items:
                value.append('offset')
                x,y = map(int, line[2].split(','))
                value.append((x,y))
                value.append(line[4])
            case items if 'is' in items and 'between' in items:
                value.append('between')
                value.append(line[3])
                value.append(line[5])
        dict_list[key] = value

    return dict_list

instructions = transform_to_dict(parse_data(data), dict_list)
#def recursion_start(dict_list):
def find(name):
    if name in cached_coords:
        return cached_coords[name]
    else:
        inst = instructions[name][0]
        match(inst):
            case 'coord':
                cached_coords[name] = instructions[name][1]
            case 'offset':
                param = instructions[name][2]
                if param not in cached_coords:
                    find(param)
                x, y = instructions[name][1]
                k, g = cached_coords[param]
                result = (x+k, y+g)
                cached_coords[name] = result
            case 'between':
                param1 = instructions[name][1]
                param2 = instructions[name][2]
                if param1 not in cached_coords:
                    find(param1)
                if param2 not in cached_coords:
                    find(param2)
                i, j = cached_coords[param1]
                z, u = cached_coords[param2]
                result = ((i+z)/2, (j+u)/2)
                cached_coords[name] = result
        return cached_coords[name]
#print(find('X'))


####

lines = parse_data(data)

# 1. give every name a number
index = {}
for line in lines:
    names = [line[0]]
    if 'from' in line:
        names.append(line[4])
    elif 'between' in line:
        names.append(line[3])
        names.append(line[5])
    for name in names:
        if name not in index:
            index[name] = len(index)

M = np.zeros((len(lines), len(index)))
R = np.zeros((len(lines), 2))

for row, line in enumerate(lines):
    if 'at' in line:                       
        # A = (x, y)
        M[row, index[line[0]]] = 1
        R[row] = list(map(int, line[3].split(',')))
    elif 'from' in line:                    
        # B - A = (dx, dy)
        M[row, index[line[0]]] = 1
        M[row, index[line[4]]] = -1
        R[row] = list(map(int, line[2].split(',')))
    elif 'between' in line:                 
        # 2*D - E - B = (0, 0)
        M[row, index[line[0]]] = 2
        M[row, index[line[3]]] = -1
        M[row, index[line[5]]] = -1

# im a lazy ass mofoger
solution = np.linalg.lstsq(M, R, rcond=None)[0]

for name in ['SHOVEL', 'X']:
    x, y = solution[index[name]]
    print(name, f'{round(x)},{round(y)}')