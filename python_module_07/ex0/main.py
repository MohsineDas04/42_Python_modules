from ex0 import CreatureCard


def main():
    creature = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)
    print(f"Creature Info: \n{creature.get_card_info()}\n")
    mana = 6
    print(f"Playing Fire Dragon with {mana} mana available")
    isp = creature.is_playable(mana)
    print(f"Playable: {isp}")
    if isp:
        print(f"Play result: {creature.play(creature.get_card_info())}\n")
        att_result = creature.attack_target("Goblin Warrior")
        print(f"Attack result: {att_result}\n")

    mana = 3
    print("Testing insufficient mana (3 available):")
    isp = creature.is_playable(mana)
    print(f"Playabale: {isp}")


if __name__ == "__main__":
    try:
        print("=== DataDeck Card Foundation ===\n")
        print("Testing Abstract Base Class Design:")
        main()
        print("\nAbstract pattern successfully demonstrated!")
    except Exception as e:
        print(f"catched a {type(e).__name__}: {e}")
        exit(1)
