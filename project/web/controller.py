from flask import Flask, request, jsonify
from domain.interfaces import IGameService
from datasource.repository import GameRepository
from web.mappers import WebMapper
from domain.models import Game

def create_app(game_service: IGameService, repository: GameRepository):
    app = Flask(__name__)

    @app.route('/game/<uuid>', methods=['POST'])
    def play_game(uuid):
        game = repository.get(uuid)
        if not game:
            return jsonify({"error": "Game not found"}), 404

        data = request.get_json()
        if not data or 'field' not in data:
            return jsonify({"error": "Invalid request body"}), 400
        
        try:
            new_field_domain = WebMapper.to_domain_field(data['field']['matrix'])
        except Exception:
            return jsonify({"error": "Invalid matrix format"}), 400

        if not game_service.validate_field(game, new_field_domain):
            return jsonify({"error": "Invalid move: previous moves were changed"}), 400
        
        game.field = new_field_domain

        if game_service.check_game_over(game):
            repository.save(game) # Сохраняем финальное состояние
            return jsonify(WebMapper.to_web(game).dict())

        updated_field = game_service.get_next_move(game)
        game.field = updated_field

        repository.save(game)
        return jsonify(WebMapper.to_web(game).dict())

    @app.route('/game', methods=['POST'])
    def create_game():
        new_game = Game.create_new()
        repository.save(new_game)
        return jsonify(WebMapper.to_web(new_game).dict()), 201

    return app