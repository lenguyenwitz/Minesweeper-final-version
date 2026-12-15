import tkinter as tk
import random

ROWS, COLS, MINES = 16, 16, 40

NUM_COLORS = {1: "blue", 2: "green", 3: "red", 4: "navy",
              5: "maroon", 6: "teal", 7: "black", 8: "gray"}

root = tk.Tk()
root.title("Dò mìn")
root.resizable(False, False)

title = tk.Label(root, text="Minesweeper", font=("Arial", 18, "bold"), fg="green")
title.pack(pady=(8, 0))

top = tk.Frame(root)
top.pack(fill="x", padx=15, pady=8)

flag_label = tk.Label(top, font=("Arial", 14, "bold"), fg="red")
flag_label.pack(side="left")

restart_btn = tk.Button(top, text="Chơi lại", font=("Arial", 12),
                        command=lambda: new_game())
restart_btn.pack(side="right")

status = tk.Label(root, text="", font=("Arial", 12))
status.pack()

board = tk.Frame(root, padx=10, pady=10)
board.pack()

buttons = [[None] * COLS for _ in range(ROWS)]
for r in range(ROWS):
    for c in range(COLS):
        btn = tk.Button(board, width=3, height=1, font=("Arial", 12, "bold"),
                        bg="#c0c0c0", activebackground="#c0c0c0",
                        relief="flat", bd=2,
                        command=lambda r=r, c=c: left_click(r, c))
        btn.grid(row=r, column=c, padx=1, pady=1)
        btn.bind("<Button-3>", lambda e, r=r, c=c: right_click(r, c))
        btn.bind("<Button-2>", lambda e, r=r, c=c: right_click(r, c))  # Mac
        buttons[r][c] = btn

def neighbors(r, c):
    """Trả về các ô lân cận (tối đa 8 ô) nằm trong lưới."""
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            nr, nc = r + dr, c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS:
                yield nr, nc

def update_flag_label():
    flags = sum(sum(row) for row in flagged)
    flag_label.config(text=f"Mìn còn lại: {MINES - flags}")

def new_game():
    global is_mine, count, revealed, flagged, mines_placed, game_over, revealed_total
    is_mine = [[False] * COLS for _ in range(ROWS)]
    count = [[0] * COLS for _ in range(ROWS)]
    revealed = [[False] * COLS for _ in range(ROWS)]
    flagged = [[False] * COLS for _ in range(ROWS)]
    mines_placed = False
    game_over = False
    revealed_total = 0

    for r in range(ROWS):
        for c in range(COLS):
            buttons[r][c].config(text="", bg="#c0c0c0", fg="black", relief="flat")
    status.config(text="Bấm một ô để bắt đầu")
    update_flag_label()

def place_mines(safe_r, safe_c):
    """Đặt mìn ngẫu nhiên, trừ ô vừa bấm để lần đầu luôn an toàn."""
    cells = [(r, c) for r in range(ROWS) for c in range(COLS)
             if (r, c) != (safe_r, safe_c)]
    for r, c in random.sample(cells, MINES):
        is_mine[r][c] = True

    for r in range(ROWS):
        for c in range(COLS):
            count[r][c] = sum(1 for nr, nc in neighbors(r, c) if is_mine[nr][nc])

def reveal(r, c):
    """Mở ô. Nếu ô trống (0 mìn xung quanh) thì mở đệ quy các ô lân cận."""
    global revealed_total
    if revealed[r][c] or flagged[r][c]:
        return

    revealed[r][c] = True
    revealed_total += 1
    btn = buttons[r][c]
    btn.config(bg="#e8e8e8", relief="flat")

    if count[r][c] == 0:
        btn.config(text="")
        for nr, nc in neighbors(r, c):
            reveal(nr, nc)
    else:
        btn.config(text=str(count[r][c]), fg=NUM_COLORS[count[r][c]])

def check_win():
    global game_over
    if revealed_total == ROWS * COLS - MINES:
        game_over = True
        status.config(text="Bạn thắng!")

def lose():
    global game_over
    game_over = True
    status.config(text="Bạn thua! Trúng mìn rồi.")
    # Hiện toàn bộ mìn còn lại
    for r in range(ROWS):
        for c in range(COLS):
            if is_mine[r][c] and not flagged[r][c]:
                buttons[r][c].config(text="X", bg="#ffb3b3", fg="black")

def left_click(r, c):
    global mines_placed
    if game_over or revealed[r][c] or flagged[r][c]:
        return

    if not mines_placed:
        place_mines(r, c)
        mines_placed = True
        status.config(text="Đang chơi...")

    if is_mine[r][c]:
        buttons[r][c].config(text="X", bg="red", fg="black")
        lose()
        return

    reveal(r, c)
    check_win()

def right_click(r, c):
    if game_over or revealed[r][c]:
        return
    flagged[r][c] = not flagged[r][c]
    buttons[r][c].config(text="F" if flagged[r][c] else "", fg="red")
    update_flag_label()

new_game()
root.mainloop()