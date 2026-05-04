from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable
from random import randint


class TournamentCard(Card, Combatable, Rankable):
    def __init__(self, name: str, cost: int, rarity: str):
        super().__init__(name, cost, rarity)
        self.wins = 0
        self.losses = 0
        self.total_games = 0
        self.rating = 1200

    def play(self, game_state: dict) -> dict:
        self.total_games += 1
        return {}

    def attack(self, target) -> dict:
        return {"attacker": self.name, "target": target}

    def calculate_rating(self) -> int:
        return self.rating

    def get_tournament_stats(self) -> dict:
        return {
            "player": self.name,
            "total_games": self.total_games,
            "wins": self.wins,
            "rating": self.rating,
        }

    def defend(self, incoming_damage: int) -> dict:
        taken = randint(0, incoming_damage)
        return {
            "defender": self.name,
            "damage_taken": taken,
            "damage_blocked": incoming_damage - taken,
            "still_alive": True,
        }

    def get_combat_stats(self) -> dict:
        return vars(self)

    def update_wins(self, wins: int) -> None:
        self.wins += wins
        self.rating += wins * 16

    def update_losses(self, losses: int) -> None:
        self.losses += losses
        self.rating -= losses * 16

    def get_rank_info(self) -> dict:
        return {"name": self.name, "rating": self.rating}
