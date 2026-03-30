
def create_board():
    return [[None, None, None],
            [None, None, None],
            [None, None, None]]


def get_possible_moves(board):
    moves = []
    for i in range(3):
        for j in range(3):
            if board[i][j] is None:
                moves.append((i, j))
    return moves


def make_move(board, move, player):
    new_board = [row[:] for row in board]
    new_board[move[0]][move[1]] = player
    return new_board


def check_winner(board):
    # Satırlar
    for row in board:
        if row[0] == row[1] == row[2] and row[0] is not None:
            return row[0]
    
    # Sütunlar
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] is not None:
            return board[0][col]
    
    # Çaprazlar
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not None:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not None:
        return board[0][2]
    
    return None


def is_terminal(board):
    if check_winner(board) is not None:
        return True
    if len(get_possible_moves(board)) == 0:
        return True
    return False


def evaluate(board):
    winner = check_winner(board)
    if winner == "X":
        return 10
    elif winner == "O":
        return -10
    else:
        return 0


def print_board(board):
    symbols = {None: ".", "X": "X", "O": "O"}
    print()
    for row in board:
        print("  " + " | ".join(symbols[cell] for cell in row))
    print()