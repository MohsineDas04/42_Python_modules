from ex0.Card import Card


class SpellCard(Card):
    def __init__(self, name: str, cost: int, rarity: str, effect_type: str):
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type
        self.type = "Spell"

    def play(self, game_state: dict) -> dict:
        _ = game_state
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": self.effect_type,
        }

    def resolve_effect(self, targets: list) -> dict:
        return {
            "spell_cast": self.name,
            "effect_applied": self.effect_type,
            "targets_affected": targets,
        }
