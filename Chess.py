pieces = {
    "r": "♜", "n": "♞", "b": "♝", "q": "♛", "k": "♚", "p": "♟",
    "R": "♖", "N": "♘", "B": "♗", "Q": "♕", "K": "♔", "P": "♙",
    ".": " "
}

# Initial board (FEN-like setup)
board = [
    list("rnbqkbnr"),
    list("pppppppp"),
    list("........"),
    list("........"),
    list("........"),
    list("........"),
    list("PPPPPPPP"),
    list("RNBQKBNR")
]

# Draw board with 3D shading
def draw_board():
    print("   a  b  c  d  e  f  g  h")
    print("  +" + "---+" * 8)
    for i in range(8):
        row = f"{8 - i} |"
        for j in range(8):
            cell = board[i][j]
            symbol = pieces[cell]

            # 3D shading: dark & light backgrounds
            if (i + j) % 2 == 0:
                row += f" {symbol} |"   # light square
            else:
                row += f"\033[100m {symbol} \033[0m|"  # dark square with grey bg

        print(row + f" {8 - i}")
        print("  +" + "---+" * 8)
    print("   a  b  c  d  e  f  g  h")

# Convert move like 'e2e4' → coordinates
def parse_move(move):
    try:
        col1, row1, col2, row2 = move[0], move[1], move[2], move[3]
        x1, y1 = ord(col1) - ord("a"), 8 - int(row1)
        x2, y2 = ord(col2) - ord("a"), 8 - int(row2)
        return (y1, x1, y2, x2)
    except:
        return None

# Make a move (no legality checks yet)
def make_move(move):
    coords = parse_move(move)
    if not coords:
        print("Invalid input! Use format like e2e4.")
        return False
    y1, x1, y2, x2 = coords
    piece = board[y1][x1]
    if piece == ".":
        print("No piece at starting square!")
        return False
    board[y2][x2] = piece
    board[y1][x1] = "."
    return True

# Main game loop
def play():
    draw_board()
    while True:
        move = input("Enter your move (e.g., e2e4, or 'q' to quit): ").strip()
        if move.lower() == "q":
            break
        if len(move) == 4 and make_move(move):
            draw_board()
        else:
            print("Try again!")

if __name__ == "__main__":
    play()
