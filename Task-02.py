import numpy as np
from collections import deque

# -----------------------------------
# INPUT 5x5 MATRIX
# -----------------------------------

matrix = np.array([
    [1, 1, 0, 0, 0],
    [1, 1, 0, 1, 1],
    [0, 0, 1, 1, 0],
    [0, 1, 1, 0, 0],
    [1, 0, 0, 0, 1]
])

print("Input Matrix:\n")
print(matrix)

# -----------------------------------
# NEIGHBOR FUNCTIONS
# -----------------------------------

def get_4_neighbors(x, y, rows, cols):
    neighbors = []

    directions = [(-1,0), (1,0), (0,-1), (0,1)]

    for dx, dy in directions:
        nx, ny = x + dx, y + dy

        if 0 <= nx < rows and 0 <= ny < cols:
            neighbors.append((nx, ny))

    return neighbors


def get_8_neighbors(x, y, rows, cols):
    neighbors = []

    directions = [
        (-1,0), (1,0), (0,-1), (0,1),
        (-1,-1), (-1,1), (1,-1), (1,1)
    ]

    for dx, dy in directions:
        nx, ny = x + dx, y + dy

        if 0 <= nx < rows and 0 <= ny < cols:
            neighbors.append((nx, ny))

    return neighbors


# -----------------------------------
# CHECK ADJACENCY
# -----------------------------------

p1 = (0, 0)
p2 = (3, 2)

rows, cols = matrix.shape

if p2 in get_4_neighbors(p1[0], p1[1], rows, cols):
    print("\n4-Adjacent")
else:
    print("\nNot 4-Adjacent")

if p2 in get_8_neighbors(p1[0], p1[1], rows, cols):
    print("8-Adjacent")
else:
    print("Not 8-Adjacent")


# -----------------------------------
# CONNECTIVITY USING BFS
# -----------------------------------

def is_connected(matrix, start, end):

    rows, cols = matrix.shape

    visited = set()

    queue = deque([start])

    while queue:

        x, y = queue.popleft()

        if (x, y) == end:
            return True

        visited.add((x, y))

        for nx, ny in get_4_neighbors(x, y, rows, cols):

            if matrix[nx][ny] == 1 and (nx, ny) not in visited:
                queue.append((nx, ny))

    return False


start = (0, 0)
end = (3, 2)

if is_connected(matrix, start, end):
    print(f"\n{start} and {end} are Connected")
else:
    print(f"\n{start} and {end} are NOT Connected")


# -----------------------------------
# FIND PATH BETWEEN TWO PIXELS
# -----------------------------------

def find_path(matrix, start, end):

    rows, cols = matrix.shape

    queue = deque([(start, [start])])

    visited = set()

    while queue:

        (x, y), path = queue.popleft()

        if (x, y) == end:
            return path

        visited.add((x, y))

        for nx, ny in get_4_neighbors(x, y, rows, cols):

            if matrix[nx][ny] == 1 and (nx, ny) not in visited:
                queue.append(((nx, ny), path + [(nx, ny)]))

    return None


start = (0, 0)
end = (1, 1)

path = find_path(matrix, start, end)

print("\nPath from", start, "to", end)

if path:
    print(path)
else:
    print("No Path Found")