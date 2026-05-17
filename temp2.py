import numpy as np
from collections import deque

matrix = np.array([
    [1,1,0,0,0],
    [1,1,0,1,1],
    [0,0,1,1,0],
    [0,1,1,0,0],
    [1,0,0,0,1]
])

print("input Matrix:\n")
print(matrix)

def get_4_neighbors(x,y,rows,cols):
    neighbors = []
    directions = [(-1,0),(1,0),(0,-1),(0,1)]

    for dx, dy in directions:
        nx, ny = x+dx, y+dy
        
        if 0<= nx <rows and 0<= ny <cols:
            neighbors.append((nx,ny))
    return neighbors

def get_8_neighbors(x,y,rows,cols):
    neighbors = []

    directions = [
        (-1,0),(1,0),(0,-1),(0,1),
        (-1,-1),(1,1),(1,-1),(1,1)
    ]

    for dx, dy in directions:
        nx,ny = x + dx, y + dy

        if 0<= nx <rows and 0<= ny <cols:
            neighbors.append((nx,ny))
    return neighbors

p1 = (0,0)
p2 = (3,2)

rows, cols = matrix.shape

if p2 in get_4_neighbors(p1[0],p1[1],rows,cols):
    print("\n4-Adjacent")
else: print("\Not $-Adjacent")

if p2 in get_8_neighbors(p1[0],p1[1],rows,cols):
    print("8-Adjacent")
else : print("Not *-Adjacent")

def is_connected(matrix,start,end)
    rows,cols = matrix.shape
    visited = set()
    queue = deque([start])

    while queue:
        x,y = queue.popleft()
        if(x,y)==end:
            return True
        visited.add((x,y))

        for nx,ny in get_4_neighbors(x,y,rows,cols):
            if matrix[nx][ny] == 1 and (nx,ny) not in visited:
                queue.append((nx,ny))
    return False
start = (0,0)
end = (3,2)

if is_connected(matrix, start, end):
    print(f"\n{start} and {end} are Connected")
else:
    print(f"\n{start} and {end} are NOT Connected")

def find_path(matrix,start,end):
    rows,cols = matrix.shape

    queue = deque([(start,[start])])
    visited = set()

    while queue:
        (x,y),path = queue.popleft()

        if(x,y) == end:
            return path
        visited.add((x,y))
        for nx,ny in get_4_neighbors(x,y,rows,cols) not in visited:
            queue.append ( ((nx,ny),path+[(nx,ny)]))
    return None
