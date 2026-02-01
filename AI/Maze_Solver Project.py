import queue

maze = [
    ["O", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#"],  
    [" ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#", " ", "#"],
    ["#", " ", "#", "#", " ", "#", " ", " ", "#", " ", "#", " ", "#", " ", " ", " ", "#"],
    ["#", " ", " ", " ", " ", " ", "#", " ", " ", "#", "#", "#", "#", "#", "#", "#", "#"],
    ["#", " ", "#", " ", "#", " ", " ", " ", " ", " ", "#", " ", "#", " ", " ", " ", "#"],
    ["#", " ", "#", " ", " ", " ", " ", "#", "#", " ", " ", " ", "#", " ", " ", " ", "#"],
    ["#", " ", " ", " ", " ", " ", "#", " ", " ", "#", " ", " ", " ", " ", "#", " ", "#"],
    ["#", " ", "#", " ", "#", "#", "#", "#", "#", " ", "#", " ", "#", "#", "#", " ", "#"],
    ["#", " ", "#", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", " ", "#"],  
    ["#", " ", "#", " ", " ", "#", " ", " ", " ", "#", "#", " ", " ", " ", " ", " ", "#"],
    ["#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", "#", " ", "X"]
]

def find_start(maze):
    for i, row in enumerate(maze):
        for j, cell in enumerate(row):
            if cell == "O":
                return (i, j)

def find_neighbors(maze, r, c):
    neighbors = []
    if r > 0: neighbors.append((r - 1, c))
    if r < len(maze) - 1: neighbors.append((r + 1, c))
    if c > 0: neighbors.append((r, c - 1))
    if c < len(maze[0]) - 1: neighbors.append((r, c + 1))
    return neighbors

def bfs(maze):
    start = find_start(maze)
    q = queue.Queue()
    q.put((start, [start]))
    visited = {start}

    while not q.empty():
        (r, c), path = q.get()

        if maze[r][c] == "X":
            return path

        for nr, nc in find_neighbors(maze, r, c):
            if (nr, nc) not in visited and maze[nr][nc] != "#":
                visited.add((nr, nc))
                q.put(((nr, nc), path + [(nr, nc)]))
    return None

def print_maze(maze, path=None):
    if path:
        maze_copy = [row[:] for row in maze]
        for r, c in path[1:-1]:
            maze_copy[r][c] = "*"
        maze_to_print = maze_copy
    else:
        maze_to_print = maze
    for row in maze_to_print:
        print("".join(row))

path = bfs(maze)
print("Original Maze:")
print_maze(maze)
print("\nMaze with Path (O=start, X=end, *=path):")
if path:
    print_maze(maze, path)
else:
    print("No path found")