from datasource.storage import GameStorage
from datasource.mappers import DatasourceMapper
from domain.models import Game

class GameRepository:
    def __init__(self, storage: GameStorage):
        self.storage = storage

    def save(self, game: Game):
        db_model = DatasourceMapper.to_datasource(game)
        self.storage.save(db_model)

    def get(self, uuid: str) -> Game | None:
        db_model = self.storage.get(uuid)
        if db_model:
            return DatasourceMapper.to_domain(db_model)
        return None