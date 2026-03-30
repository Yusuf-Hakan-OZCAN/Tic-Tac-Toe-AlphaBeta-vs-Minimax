
from game_state import get_possible_moves, make_move, is_terminal, evaluate

node_count = 0


def reset_counter():
    global node_count
    node_count = 0


def get_node_count():
    return node_count


def minimax(board, depth, maximizing):

    global node_count
    node_count += 1
    
    # Base case
    if depth == 0 or is_terminal(board):
        return evaluate(board), None
    
    best_move = None
    
    if maximizing:
        value = float('-inf')
        for move in get_possible_moves(board):
            child = make_move(board, move, "X")
            result = minimax(child, depth - 1, False)[0]
            if result > value:
                value = result
                best_move = move
        return value, best_move
    else:
        value = float('inf')
        for move in get_possible_moves(board):
            child = make_move(board, move, "O")
            result = minimax(child, depth - 1, True)[0]
            if result < value:
                value = result
                best_move = move
        return value, best_move