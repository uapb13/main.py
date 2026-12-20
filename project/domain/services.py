import math
from domain.models import Game, GameField
from domain.interfaces import IGameService

class GameService(IGameService):
    
    def get_next_move(self, game: Game) -> GameField:
        new_field = game.field.copy()
        best_score = -math.inf
        best_move = None

        for i in range(3):
            for j in range(3):
                if new_field.matrix[i][j] == 0:
                    new_field.matrix[i][j] = 2 # Ход компьютера
                    score = self._minimax(new_field.matrix, 0, False)
                    new_field.matrix[i][j] = 0 # Откат
                    
                    if score > best_score:
                        best_score = score
                        best_move = (i, j)

        if best_move:
            new_field.matrix[best_move[0]][best_move[1]] = 2
            
        return new_field

    def _minimax(self, board, depth, is_maximizing):
        if self._check_win(board, 2): return 10 - depth
        if self._check_win(board, 1): return depth - 10
        if not any(0 in row for row in board): return 0

        if is_maximizing:
            best_score = -math.inf
            for i in range(3):
                for j in range(3):
                    if board[i][j] == 0:
                        board[i][j] = 2
                        score = self._minimax(board, depth + 1, False)
                        board[i][j] = 0
                        best_score = max(score, best_score)
            return best_score
        else:
            best_score = math.inf
            for i in range(3):
                for j in range(3):
                    if board[i][j] == 0:
                        board[i][j] = 1
                        score = self._minimax(board, depth + 1, True)
                        board[i][j] = 0
                        best_score = min(score, best_score)
            return best_score

    def _check_win(self, board, player):
        for i in range(3):
            if all(board[i][j] == player for j in range(3)): return True
            if all(board[j][i] == player for j in range(3)): return True
        if board[0][0] == board[1][1] == board[2][2] == player: return True
        if board[0][2] == board[1][1] == board[2][0] == player: return True
        return False

    def validate_field(self, current_game: Game, new_field: GameField) -> bool:
        old_matrix = current_game.field.matrix
        new_matrix = new_field.matrix
        
        diff_count = 0
        for i in range(3):
            for j in range(3):
                if old_matrix[i][j] != new_matrix[i][j]:
                    if old_matrix[i][j] != 0:
                        return False
                    if new_matrix[i][j] != 1:
                        return False
                    diff_count += 1
        
        return diff_count <= 1

    def check_game_over(self, game: Game) -> bool:
        matrix = game.field.matrix
        return (self._check_win(matrix, 1) or 
                self._check_win(matrix, 2) or 
                not any(0 in row for row in matrix))