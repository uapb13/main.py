from domain.models import Game, GameField
from web.models import GameResponseSchema, FieldSchema

class WebMapper:
    @staticmethod
    def to_web(game: Game) -> GameResponseSchema:
        return GameResponseSchema(
            uuid=game.uuid,
            field=FieldSchema(matrix=game.field.matrix)
        )
    
    @staticmethod
    def to_domain_field(matrix: list[list[int]]) -> GameField:
        return GameField(matrix=matrix)