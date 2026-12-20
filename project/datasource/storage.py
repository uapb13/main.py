from threading import Lock
from typing import Dict
from datasource.models import GameDbModel

class GameStorage:
    def __init__(self):
        self._data: Dict[str, GameDbModel] = {}
        self._lock = Lock()

    def save(self, game_db: GameDbModel):
        with self._lock:
            self._data[game_db.uuid] = game_db

    def get(self, uuid: str) -> GameDbModel | None:
        with self._lock:
            return self._data.get(uuid)