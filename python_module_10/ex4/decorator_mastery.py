from typing import Callable, Any
from functools import wraps
from time import time
from random import randint


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        print(f"Casting {func.__name__}...")
        start_time = time()
        total = func(*args, **kwargs)
        end_time = time()
        print(f"Spell completed in {end_time - start_time:.9f} seconds")
        return total

    return wrapper


def power_validator(min_power: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            if "power" in kwargs:
                power = kwargs["power"]
            elif isinstance(args[0], int):
                power = args[0]
            else:
                power = args[2]
            if power < min_power:
                return "Insufficient power for this spell"
            return func(power, **kwargs)

        return wrapper

    return decorator


def retry_spell(max_repeats: int) -> Callable:

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            i = 0
            while i < max_repeats:
                try:
                    res = func(*args, **kwargs)
                    return res
                except Exception:
                    print(
                        "Spell failed, retrying...",
                        f"(attempt {i}/{max_repeats})",
                    )
                    i += 1
                    continue

            return f"Spell casting failed after {max_repeats} attempts"

        return wrapper

    return decorator


def main() -> None:
    print("Testing spell timer..")

    @spell_timer
    def store_hun() -> int:
        total = 0
        for i in range(100):
            total += i
        return total

    print(f"result: {store_hun()}")
    print("\nTesting power_validator...")

    @power_validator(100)
    def attack(power: int) -> str:
        return "the opponent is damaged !"

    print(f"testing with attack(50): {attack(50)}")
    print(f"testing with attack(500): {attack(500)}")
    print("\nTesting retry spell...")

    @retry_spell(11)
    def destory(mana: int) -> Any:
        if mana < randint(1, 10):
            raise Exception("Not enough")
        return "opponent is destoryed by 25%, keep it up"

    print(destory(2))
    print("\nTesting MageGuild...")

    class MageGuild:
        @staticmethod
        def validate_mage_name(name: str) -> bool:
            if len(name) < 3 or not name.replace(" ", "").isalpha():
                return False
            return True

        @power_validator(10)
        def cast_spell(self, spell_name: str, power: int) -> str:
            return f"Successfully cast {spell_name} with {power} power"

    mg_ins = MageGuild()

    print(mg_ins.validate_mage_name("aa"))
    print(mg_ins.validate_mage_name("Flower"))
    print(mg_ins.cast_spell(spell_name="Flower", power=15))
    print(mg_ins.cast_spell(spell_name="Flower", power=5))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"catched a {type(e).__name__}: {e}")
