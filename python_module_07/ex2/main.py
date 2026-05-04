from ex2.EliteCard import EliteCard


def main():
    elite_ins = EliteCard("Arcane Warrior", 4, "Legendary", 5)
    print("EliteCard capabilities:")
    print("- Card: ['play', 'get_card_info', 'is_playable']")
    print("- Combatable: ['attack', 'defend', 'get_combat_stats']")
    print("- Magical: ['cast_spell', 'channel_mana', 'get_magic_stats']\n")
    print("Playing Arcane Warrior (Elite Card):\n")
    print("Combat phase:")
    print(f"Attack result: {elite_ins.attack('Enemy')}")
    print(f"Defense result: {elite_ins.defend(5)}")
    print()
    print("Magic phase:")
    print(
        f"Spell cast: "
        f"{elite_ins.cast_spell('Fireball', ['Enemy1', 'Enemy2', 'Enemy3'])}"
    )
    print(f"Mana channel: {elite_ins.channel_mana(3)}\n")


if __name__ == "__main__":
    try:
        print("\n=== DataDeck Ability System ===\n")
        main()
        print("Multiple interface implementation successful!")
    except Exception as e:
        print(f"catched a {type(e).__name__}: {e}")
