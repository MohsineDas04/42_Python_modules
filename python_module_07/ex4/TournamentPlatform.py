from ex4.TournamentCard import TournamentCard
from random import randint, shuffle


class TournamentPlatform:
    def __init__(self) -> None:
        self.cards = {}
        self.matches_played = 0

    def register_card(self, card: TournamentCard) -> str:
        raw_name = card.name.split()[-1].lower()
        card_id = f"{raw_name}_{randint(0, 999):03}"
        self.cards[card_id] = card
        return card_id

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        card1 = self.cards.get(card1_id)
        card2 = self.cards.get(card2_id)

        if not card1 or not card2:
            raise ValueError(
                "all the cards should be registered before starting a match."
            )

        players = [card1, card2]
        for i in range(10):
            shuffle(players)
        winner, loser = players[0], players[1]
        winner_id = card1_id if winner == card1 else card2_id
        loser_id = card1_id if loser == card1 else card2_id

        winner.update_wins(1)
        loser.update_losses(1)

        winner_rating = winner.calculate_rating()
        loser_rating = loser.calculate_rating()

        self.matches_played += 1

        return {
            "winner": winner_id,
            "loser": loser_id,
            "winner_rating": winner_rating,
            "loser_rating": loser_rating,
        }

    def get_leaderboard(self) -> list:
        ld = sorted(self.cards.values(), key=lambda c: c.rating, reverse=True)
        return [
            f"{i}-- {c.name} Rating: {c.rating} ({c.wins}-{c.losses})"
            for i, c in enumerate(ld, start=1)
        ]

    def generate_tournament_report(self) -> dict:
        total_cards = len(self.cards)
        total = 0
        for c in self.cards.values():
            total += c.rating
        avg_rating = int(total / total_cards)
        return {
            "total_cards": total_cards,
            "matches_played": self.matches_played,
            "avg_rating": avg_rating,
            "platform_status": "active",
        }
