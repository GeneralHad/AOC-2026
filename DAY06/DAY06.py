import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import get_input
from collections import Counter
data = get_input(6)
# data = """7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3
# """
#print(data)

graph = {}

#cultivate the hashmap
# its just the dict representation of the graph. 
for lines in data.splitlines():
    key, values = lines.split('-')
    values = values.split(',')
    for value in values: 
        graph.setdefault(key, set()).add(value)
        graph.setdefault(value, set()).add(key)
#print(graph)
# returns a dict, that shows how many neighbours a node has. and says the 4 corners 
starter = []
graph_sizes = {}
for candidates in graph.keys(): 
    graph_sizes[candidates] = len(graph[candidates])
    if graph_sizes[candidates] == 2: 
        starter.append(candidates)

# just calculates the gridsize. 
count = Counter(graph_sizes.values())
size =2 * (((count[3]//4 ) + 2) // 2 )

#print(starter)
solution_dict = {}
for start in starter:
    seen = {start}
    wave = {start}


    for i in range(size):
        new_wave = set()
        for light in wave:
            for neighbor in graph[light]:
                if neighbor not in seen:
                    new_wave.add(neighbor)
                    seen.add(neighbor)
        wave = new_wave

    solution_dict[start] = wave

commonground = solution_dict[starter[0]]
for wave in solution_dict.values():
    commonground = commonground & wave

#print(commonground)

sorted_ids = {
    1   : (47,30),
    2   : (29,59),
    3   : (56,35),
}

dict_starter_indexes = {}
for start in starter: 
        e_1, e_2 = graph[start]
        pos = {start: (0,0), e_1: (1,0), e_2: (0,1)}
        queue = {e_1, e_2}

        while queue:
            new_queue = set()
            for q in queue:
                for neigh in graph[q]:
                    if neigh not in pos:
                        placed_neigh = [pos[n] for n in graph[neigh] if n in pos]
                        if len(placed_neigh) == 2:
                            (x1,y1), (x2,y2) = placed_neigh
                            pos[neigh] = (max(x1,x2), max(y1,y2))
                        else:
                            x, y = placed_neigh[0]
                            if x == 0:
                                pos[neigh] = (0, y+1)
                            else: 
                                pos[neigh] = (x+1, y)
                        new_queue.add(neigh)
            queue = new_queue
        tx, ty = sorted_ids[1]
        x ,y = pos['1']
        dx = tx-x 
        dy = ty-y

        x2, y2 = pos['2']
        fits_2 = (x2+dx, y2+dy) == sorted_ids[2]

        x3, y3 = pos['3']
        fits_3 = (x3+dx, y3+dy) == sorted_ids[3]

        if fits_2 and fits_3:
            x,y = pos['2026']
            print(x+dx,y+dy)