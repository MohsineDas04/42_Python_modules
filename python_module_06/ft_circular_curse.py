try:
    from alchemy.grimoire import validate_ingredients

    print("Testing ingredient validation:")
    print('validate_ingredients("fire air"): ', end="")
    print(validate_ingredients("fire air"))
    print('validate_ingredients("dragom scales"): ', end="")
    print(validate_ingredients("dragom scales"))
    print()
except Exception as e:
    print(f"catched a {type(e)}: {e}")
    print()

try:
    from alchemy.grimoire import record_spell

    print("Testing spell recording with validation: ")
    print('record_spell("Fireball", "fire air"): ', end="")
    print(record_spell("Fireball", "fire air"))
    print('record_spell("Dark Magic", "shadow"): ', end="")
    print(record_spell("Dark Magic", "shadow"))
    print()
except Exception as e:
    print(f"catched a {type(e).__name__}: {e}")
    print()

try:
    from alchemy.grimoire.spellbook import record_spell

    print("Testing late import technique: ")
    print('record_spell("Lightning", "air"): ')
    print(record_spell("Lightning", "air"))
    print()
except Exception as e:
    print(f"catched a {type(e)}: {e}")
    print(e)


print("\nCircular dependency curse avoided using late imports!")
print("All spells processed safely!")
