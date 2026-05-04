from ex3.GameStrategy import GameStrategy


class AggressiveStrategy(GameStrategy):
    def execute_turn(self, hand: list, battlefield: list) -> dict:
        available_mana = 5
        played_cards = []
        mana_used = 0
        damage_dealt = 0

        for card in sorted(hand, key=lambda c: c.cost):
            if mana_used + card.cost <= available_mana:
                card.play({})
                played_cards.append(card.name)
                mana_used += card.cost
                if hasattr(card, "attack"):
                    damage_dealt += card.attack
                elif card.type == "Spell" and card.effect_type == "damage":
                    damage_dealt += 5

        return {
            "cards_played": played_cards,
            "mana_used": mana_used,
            "targets_attacked": self.prioritize_targets(battlefield),
            "damage_dealt": damage_dealt,
        }

    def get_strategy_name(self) -> str:
        return "AggressiveStrategy"

    def prioritize_targets(self, available_targets: list) -> list:
        return available_targets if available_targets else ["Enemy Player"]
