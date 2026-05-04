from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical
from random import randint


class EliteCard(Card, Combatable, Magical):
    def __init__(self, name: str, cost: int, rarity: str, damage: int):
        super().__init__(name, cost, rarity)
        self.damage = damage
        self.type = "Elite"
        self.combat_type = "melee"
        self.mana = 0

    def play(self, game_state: dict) -> dict:
        _ = game_state
        return {
            "name": self.name,
            "cost": self.cost,
            "type": self.type,
            "damage": self.damage,
        }

    def attack(self, target) -> dict:
        return {
            "attacker": self.name,
            "target": target,
            "damage": self.damage,
            "combat_type": self.combat_type,
        }

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        return {
            "caster": self.name,
            "spell": spell_name,
            "targets": targets,
            "mana_used": self.cost,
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

    def channel_mana(self, amount: int) -> dict:
        self.mana += amount
        return {"channeled": amount, "total_mana": self.mana}

    def get_magic_stats(self) -> dict:
        return vars(self)
