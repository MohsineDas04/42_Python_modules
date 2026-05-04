print("\n=== Pathway Debate Mastery ===\n")

try:
    import alchemy.transmutation.basic as bs

    print("Testing Absolute Imports (from basic.py):")
    print("lead_to_gold(): ", end="")
    print(bs.lead_to_gold())
    print("stone_to_gem(): ", end="")
    print(bs.stone_to_gem())
    print()
except Exception as e:
    print(f"catched a {type(e).__name__}: {e}")
    print()
#############################################################
try:
    import alchemy.transmutation.advanced as av

    print("Testing Relative Imports (from advanced.py)")
    print("philosophers_stone(): ", end="")
    print(av.philosophers_stone())
    print("elixir_of_life(): ", end="")
    print(av.elixir_of_life())
    print()
except Exception as e:
    print(f"catched a {type(e).__name__}: {e}")
    print()

try:
    import alchemy

    print("Testing Package Access:")
    print("alchemy.transmutation.lead_to_gold(): ", end="")
    print(alchemy.transmutation.lead_to_gold())
    print("alchemy.transmutation.philosophers_stone(): ", end="")
    print(alchemy.transmutation.philosophers_stone())
    print("alchemy.transmutation.stone_to_gem(): ", end="")
    print(alchemy.transmutation.stone_to_gem())
except Exception as e:
    print(f"catched a {type(e).__name__}: {e}")
    print()


print("\nBoth pathways work! Absolute: clear, Relative: concise")
