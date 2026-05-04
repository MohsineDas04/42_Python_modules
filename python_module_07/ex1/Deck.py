from ex0.Card import Card
from random import shuffle


class Deck:
    def __init__(self) -> None:
        self.cards = []

    def add_card(self, card: Card) -> None:
        self.cards.append(card)

    def remove_card(self, card_name: str) -> bool:
        for card in self.cards:
            if card.name == card_name:
                self.cards.remove(card)
                return True
        return False

    def shuffle(self) -> None:
        shuffle(self.cards)

    def draw_card(self) -> Card:
        return self.cards.pop()

    def get_deck_stats(self) -> dict:
        cds_len = len(self.cards)
        if not cds_len:
            return {
                "total_cards": 0,
                "creatures": 0,
                "spells": 0,
                "artifacts": 0,
                "avg_cost": 0,
            }
        cr_count = 0
        sp_count = 0
        ar_count = 0
        av_cost = 0
        for card in self.cards:
            if card.type == "Creature":
                cr_count += 1
            elif card.type == "Spell":
                sp_count += 1
            elif card.type == "Artifact":
                ar_count += 1
            av_cost += card.cost
        return {
            "total_cards": cds_len,
            "creatures": cr_count,
            "spells": sp_count,
            "artifacts": ar_count,
            "avg_cost": av_cost / cds_len,
        }
