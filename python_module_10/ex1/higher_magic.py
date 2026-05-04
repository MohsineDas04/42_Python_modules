from typing import Callable
from random import randint


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:

    def wrapper(*args, **kwargs):
        res1 = spell1(*args, **kwargs)
        res2 = spell2(*args, **kwargs)

        return (res1, res2)

    return wrapper


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def calculator(*args, **kwargs) -> str:
        result = base_spell(*args, **kwargs)
        amplified = result * multiplier
        return f"Original : {result}, Amplified: {amplified}"

    return calculator


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def spell_cast(*args, **kwargs) -> str:
        cond_ret = condition(*args, **kwargs)
        if cond_ret:
            return spell(*args, **kwargs)
        else:
            return "Spell fizzled"

    return spell_cast


def spell_sequence(spells: list[Callable]) -> Callable:
    def ordered_cast(*args, **kwargs) -> list:
        results = []
        for spell in spells:
            results.append(spell(*args, **kwargs))
        return results

    return ordered_cast


if __name__ == "__main__":
    try:
        print("\nTesting spell combiner...")

        def attack(weapon, hp) -> None:
            _ = hp
            print(f"attacked with a {weapon}")

        def heal(weapon, hp):
            _ = weapon
            result = hp + 25
            print(f"healed from {hp} to {result}")

        combiner = spell_combiner(attack, heal)

        combiner("fireball", hp=50)
        print("\nTesting power amplifier...")

        def ret_val(range: tuple[int, int]) -> int:
            return randint(range[0], range[1])

        multi = power_amplifier(ret_val, 5)
        print(multi((1, 25)))
        print("\nconditional_caster...")

        def condition(name: str) -> bool:
            if name == "dragon":
                return True
            else:
                return False

        def spell(name: str) -> str:
            return f"{name} spelled"

        caster = conditional_caster(condition, spell)
        print(caster("dragon"))
        print(caster("drag"))

        print("\nspell_sequence...")

        def sp_caster(spell: str) -> str:
            return f"{spell} casted"

        arr = [sp_caster, sp_caster, sp_caster]
        ret_cast = spell_sequence(arr)
        results = ret_cast("spell")
        no = 1
        for r in results:
            print(f"no. {no} -- {r}")
            no += 1
    except Exception as e:
        print(f"catched a {type(e).__name__}: \n{e}")
