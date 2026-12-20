import uuid
from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class GameField:
    # Матрица 3x3. 0 - пусто, 1 - игрок, 2 - компьютер
    matrix: List[List[int]] = field(default_factory=lambda: [[0]*3 for _ in range(3)])

    def copy(self):
        new_matrix = [row[:] for row in self.matrix]
        return GameField(matrix=new_matrix)

@dataclass
class Game:
    uuid: str
    field: GameField
    
    @staticmethod
    def create_new():
        return Game(uuid=str(uuid.uuid4()), field=GameField())