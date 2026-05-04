from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy


class GameEngine:
    def __init__(self) -> None:
        self.factory = None
        self.strategy = None
        self.turns_simulated = 0
        self.total_damage = 0
        self.cards_created = 0

    def configure_engine(
        self, factory: CardFactory, strategy: GameStrategy
    ) -> None:
        self.factory = factory
        self.strategy = strategy
        print(f"Factory: {type(self.factory).__name__}")
        print(f"Strategy: {type(self.strategy).__name__}")

    def simulate_turn(self) -> dict:
        if not self.strategy or not self.factory:
            raise ValueError("Engine isn't configured")
        cr = self.factory.create_creature("dragon")
        db = self.factory.create_creature("doblin")
        fr = self.factory.create_spell("fire")
        hand = [cr, db, fr]
        print(
            f"Hand: [{cr.name} ({cr.cost}), "
            f"{db.name} ({db.cost}), {fr.name} ({fr.cost})]"
        )

        print("Turn Execution:")
        print(f"Strategy: {type(self.strategy).__name__}")
        turn_ex = self.strategy.execute_turn(hand, ["monster", "micah bill"])
        self.turns_simulated += 1
        self.total_damage += turn_ex.get("damage_dealt", 0)
        self.cards_created += len(hand)
        return turn_ex

    def get_engine_status(self) -> dict:
        return {
            "turns_simulated": self.turns_simulated,
            "strategy_used": (
                self.strategy.get_strategy_name() if self.strategy else None
            ),
            "total_damage": self.total_damage,
            "cards_created": self.cards_created,
        }
