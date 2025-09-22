import math

def check_winner(cells, mark):
    winning_patterns = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    return any(all(cells[i] == mark for i in pattern) for pattern in winning_patterns)

def check_tie(cells):
    return ' ' not in cells

def free_spots(cells):
    return [i for i in range(9) if cells[i] == ' ']

def minimax(cells, depth, maximizing, alpha=-math.inf, beta=math.inf):
    if check_winner(cells, 'O'): return 1
    if check_winner(cells, 'X'): return -1
    if check_tie(cells): return 0

    if maximizing:  # AI is 'O'
        best_score = -math.inf
        for pos in free_spots(cells):
            cells[pos] = 'O'
            score = minimax(cells, depth + 1, False, alpha, beta)
            cells[pos] = ' '
            best_score = max(best_score, score)
            alpha = max(alpha, score)
            if beta <= alpha:
                break
        return best_score
    else:  # Player is 'X'
        worst_score = math.inf
        for pos in free_spots(cells):
            cells[pos] = 'X'
            score = minimax(cells, depth + 1, True, alpha, beta)
            cells[pos] = ' '
            worst_score = min(worst_score, score)
            beta = min(beta, score)
            if beta <= alpha:
                break
        return worst_score

def best_move(cells):
    best_score = -math.inf
    chosen_pos = None
    for pos in free_spots(cells):
        cells[pos] = 'O'
        score = minimax(cells, 0, False)  # simulate human next
        cells[pos] = ' '
        if score > best_score:
            best_score = score
            chosen_pos = pos
    return chosen_pos
