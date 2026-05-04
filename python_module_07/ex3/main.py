from ex3.GameEngine import GameEngine
from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveStrategy


def main():
    engine = GameEngine()
    factory = FantasyCardFactory()
    strategy = AggressiveStrategy()

    print("Configuring Fantasy Card Game...")

    engine.configure_engine(factory, strategy)

    print(f"Available types: {factory.get_supported_types()}")
    print()

    print("Simulating aggressive turn...")
    turn_result = engine.simulate_turn()

    print(f"Actions: {turn_result}")
    print()

    print("Game Report:")
    print(engine.get_engine_status())
    print()
    print("Abstract Factory + Strategy Pattern: Maximum flexibility achieved!")


if __name__ == "__main__":
    try:
        print("=== DataDeck Game Engine ===\n")
        main()
    except Exception as e:
        print(f"catched a {type(e).__name__}: {e}")
