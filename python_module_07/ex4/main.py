from ex4.TournamentCard import TournamentCard
from ex4.TournamentPlatform import TournamentPlatform


def main():
    print("\n=== DataDeck Tournament Platform ===\n")
    print("Registering Tournament Cards...")

    platform = TournamentPlatform()

    dragon = TournamentCard("Fire Dragon", 5, "Legendary")
    wizard = TournamentCard("Ice Wizard", 4, "Epic")
    wizard.rating = 1150

    dragon_id = platform.register_card(dragon)
    wizard_id = platform.register_card(wizard)

    print(f"{dragon.name} (ID: {dragon_id}):")
    print("Interfaces: [Card, Combatable, Rankable]")
    print(f"Rating: {dragon.rating}\nRecord: {dragon.wins}-{dragon.losses}\n")

    print(f"{wizard.name} (ID: {wizard_id}):")
    print("Interfaces: [Card, Combatable, Rankable]")
    print(f"Rating: {wizard.rating}\nRecord: {wizard.wins}-{wizard.losses}\n")

    print("Creating tournament match...")
    match_result = platform.create_match(dragon_id, wizard_id)
    print(f"Match result: {match_result}\n")

    print("Tournament Leaderboard:")
    for p in platform.get_leaderboard():
        print(p)
    print()

    print("Platform Report:")
    print(platform.generate_tournament_report())
    print("\n=== Tournament Platform Successfully Deployed! ===")
    print("All abstract patterns working together harmoniously!")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"catched a {type(e).__name__}: {e}")
