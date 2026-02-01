import tkinter as tk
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

CELL_SIZE = 35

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

def draw_maze(canvas, maze, path=None):
    canvas.delete("all")

    for i, row in enumerate(maze):
        for j, cell in enumerate(row):
            x1 = j * CELL_SIZE
            y1 = i * CELL_SIZE
            x2 = (j + 1) * CELL_SIZE
            y2 = (i + 1) * CELL_SIZE

            if cell == "#":
                color = "#1e1e1e"
            elif cell == "O":
                color = "#4caf50"
            elif cell == "X":
                color = "#e74c3c"
            else:
                color = "#f5f5f5"

            canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=color,
                outline="#777"
            )

    if path:
        padding = 8
        for r, c in path[1:]:
            canvas.create_oval(
                c * CELL_SIZE + padding,
                r * CELL_SIZE + padding,
                (c + 1) * CELL_SIZE - padding,
                (r + 1) * CELL_SIZE - padding,
                fill="#933368",
                outline=""
            )

def animate_path(path, index=0):
    if index >= len(path):
        return
    draw_maze(canvas, maze, path[:index + 1])
    window.after(120, animate_path, path, index + 1)

def start_bfs():
    path = bfs(maze)
    if path:
        animate_path(path)

def styled_button(text, command, bg):
    return tk.Button(
        window,
        text=text,
        command=command,
        font=("Segoe UI", 11, "bold"),
        bg=bg,
        fg="white",
        relief="flat",
        width=18,
        cursor="hand2"
    )

window = tk.Tk()
window.title("Maze Solver • BFS Visualization")
window.configure(bg="#1e1e2e")
window.resizable(False, False)

title = tk.Label(
    window,
    text="MAZE SOLVER",
    font=("Segoe UI", 20, "bold"),
    fg="white",
    bg="#1e1e2e"
)
title.pack(pady=(15, 5))

subtitle = tk.Label(
    window,
    text="Breadth First Search Algorithm",
    font=("Segoe UI", 11),
    fg="#a6adc8",
    bg="#1e1e2e"
)
subtitle.pack()

frame = tk.Frame(window, bg="#1e1e2e", bd=2, relief="ridge")
frame.pack(pady=15)

canvas = tk.Canvas(
    frame,
    width=len(maze[0]) * CELL_SIZE,
    height=len(maze) * CELL_SIZE,
    highlightthickness=0
)
canvas.pack(padx=10, pady=10)

draw_maze(canvas, maze)

styled_button("▶ START BFS", start_bfs, "#5cb85c").pack(pady=6)
styled_button("✖ EXIT", window.quit, "#d9534f").pack(pady=8)

window.update_idletasks()
window.geometry(f"{window.winfo_width()}x{window.winfo_height()}")

window.mainloop()