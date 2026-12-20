from dataclasses import dataclass

@dataclass
class GameDbModel:
    uuid: str
    matrix: list[list[int]]