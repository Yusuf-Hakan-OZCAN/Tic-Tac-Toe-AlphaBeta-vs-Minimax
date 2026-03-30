
import time
import tracemalloc
import minimax as mm
import alphabeta as ab


def measure(board, depth):
  
    # Minimax ölçümü
    mm.reset_counter()
    tracemalloc.start()
    mm_start = time.perf_counter()
    mm_result = mm.minimax(board, depth, True)
    mm_time = (time.perf_counter() - mm_start) * 1000  # ms
    mm_memory = tracemalloc.get_traced_memory()[1] / 1024  # KB
    tracemalloc.stop()
    mm_nodes = mm.get_node_count()
    
    # Alfa-Beta ölçümü
    ab.reset_counter()
    tracemalloc.start()
    ab_start = time.perf_counter()
    ab_result = ab.alphabeta(board, depth, float('-inf'), float('inf'), True)
    ab_time = (time.perf_counter() - ab_start) * 1000  # ms
    ab_memory = tracemalloc.get_traced_memory()[1] / 1024  # KB
    tracemalloc.stop()
    ab_nodes = ab.get_node_count()
    
    return {
        'depth': depth,
        'mm_nodes': mm_nodes,
        'ab_nodes': ab_nodes,
        'mm_time': mm_time,
        'ab_time': ab_time,
        'mm_memory': mm_memory,
        'ab_memory': ab_memory,
        'pruned': mm_nodes - ab_nodes,
        'best_move': ab_result[1]
    }