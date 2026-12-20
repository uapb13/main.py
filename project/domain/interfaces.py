from abc import ABC, abstractmethod
from domain.models import Game, GameField

class IGameService(ABC):
    @abstractmethod
    def get_next_move(self, game: Game) -> GameField:
        """Возвращает поле с ходом компьютера (Minimax)."""
        pass

    @abstractmethod
    def validate_field(self, current_game: Game, new_field: GameField) -> bool:
        """Проверяет, что новые ходы корректны."""
        pass

    @abstractmethod
    def check_game_over(self, game: Game) -> bool:
        """Проверяет окончание игры."""
        pass