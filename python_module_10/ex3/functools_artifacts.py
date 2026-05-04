from typing import Callable, Any, Union
from functools import reduce, partial, lru_cache, singledispatch
from operator import add, mul


def spell_reducer(spells: list[int], operation: str) -> int:
    funcs = {"add": add, "multiply": mul, "max": max, "min": min}

    return reduce(funcs[operation], spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    fire = partial(base_enchantment, power=50, element="fire")
    ice = partial(base_enchantment, power=50, element="ice")
    lightning = partial(base_enchantment, power=50, element="lightning")
    return {
        "fire_enchant": fire,
        "ice_enchant": ice,
        "lightning_enchant": lightning,
    }


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable:
    @singledispatch
    def dispatcher(spell: Any) -> Union[str, list]:
        return f"Uknown Type: {spell}"

    @dispatcher.register(int)
    def _(spell: int) -> str:
        return f"damaged {spell}"

    @dispatcher.register(str)
    def _(spell: str) -> str:
        return f"enchanted_{spell}"

    @dispatcher.register(list)
    def _(spell: list) -> list:
        cast_list = []
        for sp in spell:
            cast_list.append(f"casted {sp}")
        return cast_list

    return dispatcher


def main() -> None:
    print("Testing spell reducer...")
    red_data = [10, 20, 30, 40, 50, 60]
    print(f"add: from {red_data} to", spell_reducer(red_data, "add"))
    print(f"add: from {red_data} to", spell_reducer(red_data, "multiply"))
    print(f"max: from {red_data} to", spell_reducer(red_data, "max"))
    print("\nTesting partial_enchanter...")

    def enchanting(power: int, element: str, target: str) -> str:
        return f"enchanted_{element}, with power: {power}, target: {target}"

    fire = partial_enchanter(enchanting)["fire_enchant"]
    ice = partial_enchanter(enchanting)["ice_enchant"]
    lightning = partial_enchanter(enchanting)["lightning_enchant"]
    print(f"fire('weed'): {fire(target='weed')}")
    print(f"ice('rock'): {ice(target='rock')}")
    print(f"lightning('ground'): {lightning(target='ground')}")
    print("\nTesting memoized_fibonacci...")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")
    print("\nTesting spell_dispatcher...")
    dispatch_sys = spell_dispatcher()
    print(dispatch_sys(100))
    print(dispatch_sys("fire"))
    cast_l = dispatch_sys(["fire", "ice", "lightning"])
    print("list_cast:")
    print("\n".join(cast for cast in cast_l))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"catched a {type(e).__name__}:\n{e}")
