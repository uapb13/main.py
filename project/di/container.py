from datasource.storage import GameStorage
from datasource.repository import GameRepository
from domain.services import GameService
from web.controller import create_app

class Container:
    def __init__(self):
        self.storage = GameStorage()
        
        self.repository = GameRepository(self.storage)
        
        self.game_service = GameService()
        
        self.app = create_app(self.game_service, self.repository)

    def get_app(self):
        return self.app