
from game_state import get_possible_moves, make_move, is_terminal, evaluate

node_count = 0


def reset_counter():
    global node_count
    node_count = 0


def get_node_count():
    return node_count


def alphabeta(board, depth, alpha, beta, maximizing):
    """
    Returns: (value, best_move)
    """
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
            result = alphabeta(child, depth - 1, alpha, beta, False)[0]
            if result > value:
                value = result
                best_move = move
            if value >= beta:
                break  # Beta kesme
            alpha = max(alpha, value)
        return value, best_move
    else:
        value = float('inf')
        for move in get_possible_moves(board):
            child = make_move(board, move, "O")
            result = alphabeta(child, depth - 1, alpha, beta, True)[0]
            if result < value:
                value = result
                best_move = move
            if value <= alpha:
                break  # Alfa kesme
            beta = min(beta, value)
        return value, best_move