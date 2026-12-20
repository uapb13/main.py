from domain.models import Game, GameField
from datasource.models import GameDbModel

class DatasourceMapper:
    @staticmethod
    def to_domain(db_model: GameDbModel) -> Game:
        return Game(
            uuid=db_model.uuid,
            field=GameField(matrix=db_model.matrix)
        )

    @staticmethod
    def to_datasource(domain_model: Game) -> GameDbModel:
        return GameDbModel(
            uuid=domain_model.uuid,
            matrix=domain_model.field.matrix
        )