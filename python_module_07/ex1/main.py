from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard
from ex0 import CreatureCard
from ex1.Deck import Deck


def main():
    Deck_ins = Deck()
    cr_ins = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)
    sp_ins = SpellCard("Lightning Bolt", 3, "Common", "damage")
    ar_ins = ArtifactCard(
        "Mana Crystal", 2, "Common", 5, "Permanent: +1 mana per turn"
    )
    Deck_ins.add_card(cr_ins)
    Deck_ins.add_card(sp_ins)
    Deck_ins.add_card(ar_ins)

    print(f"Stats : {Deck_ins.get_deck_stats()}")
    print()
    Deck_ins.shuffle()
    Drew1 = Deck_ins.draw_card()
    print(f"Drew: {Drew1.name}\nplay result: {Drew1.play({})}\n")
    Drew2 = Deck_ins.draw_card()
    print(f"Drew: {Drew2.name}\nplay result: {Drew2.play({})}\n")
    Drew3 = Deck_ins.draw_card()
    print(f"Drew: {Drew3.name}\nplay result: {Drew3.play({})}\n")


if __name__ == "__main__":
    try:
        print("\n=== DataDeck Deck Builder ===\n")
        print("Building deck with different card types..")
        main()
    except Exception as e:
        print(f"catched a {type(e).__name__}: {e}\n")
    finally:
        print(
            "\nPolymorphism in action: Same interface, "
            "different card behaviors!"
        )
