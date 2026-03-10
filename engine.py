import math
import random

class TicTacToeLogic:
    def __init__(self):
        self.board = [0] * 9  # 0=empty, 1=X (Human), 2=O (AI)
        self.current_winner = None
        self.game_over = False

    def reset(self):
        self.board = [0] * 9
        self.current_winner = None
        self.game_over = False

    def get_empty_cells(self):
        return [i for i, v in enumerate(self.board) if v == 0]

    def check_winner(self):
        win_lines = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Cols
            (0, 4, 8), (2, 4, 6)              # Diagonals
        ]
        
        for a, b, c in win_lines:
            if self.board[a] == self.board[b] == self.board[c] != 0:
                self.current_winner = self.board[a]
                self.game_over = True
                return self.board[a], (a, b, c)
                
        if 0 not in self.board:
            self.current_winner = "Draw"
            self.game_over = True
            return "Draw", []
            
        return None, []

    def make_move(self, idx, player):
        if self.board[idx] == 0 and not self.game_over:
            self.board[idx] = player
            return True
        return False

    def get_ai_move(self, difficulty):
        empty = self.get_empty_cells()
        if not empty:
            return None

        if difficulty == "Easy":
            return random.choice(empty)
            
        elif difficulty == "Medium":
            if random.random() < 0.4:
                return random.choice(empty)
            return self._minimax_best_move()
            
        elif difficulty == "Hard":
            return self._minimax_best_move()

    def _minimax_best_move(self):
        best_score = -math.inf
        best_idx = -1
        
        for i in self.get_empty_cells():
            self.board[i] = 2
            score = self._minimax(0, False, -math.inf, math.inf)
            self.board[i] = 0
            
            if score > best_score:
                best_score = score
                best_idx = i
                
        return best_idx

    def _minimax(self, depth, is_max, alpha, beta):
        winner, _ = self.check_winner()
        
        # Reset state back after checking
        self.game_over = False
        self.current_winner = None
        
        if winner == 2: return 10 - depth
        if winner == 1: return depth - 10
        if winner == "Draw": return 0

        empty = self.get_empty_cells()

        if is_max:
            best = -math.inf
            for i in empty:
                self.board[i] = 2
                best = max(best, self._minimax(depth + 1, False, alpha, beta))
                self.board[i] = 0
                alpha = max(alpha, best)
                if beta <= alpha: break
            return best
        else:
            best = math.inf
            for i in empty:
                self.board[i] = 1
                best = min(best, self._minimax(depth + 1, True, alpha, beta))
                self.board[i] = 0
                beta = min(beta, best)
                if beta <= alpha: break
            return best
