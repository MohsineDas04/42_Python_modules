from typing import Callable, Any


def mage_counter() -> Callable:
    count = 0

    def call_counter() -> int:
        nonlocal count
        count += 1
        return count

    return call_counter


def spell_accumulator(initial_power: int) -> Callable:
    def power_accumulator(amount: int) -> int:
        nonlocal initial_power
        initial_power += amount
        return initial_power

    return power_accumulator


def enchantment_factory(enchantment_type: str) -> Callable:
    def item_enchanter(item_name: str) -> str:
        return f"{enchantment_type} {item_name.capitalize()}"

    return item_enchanter


def memory_vault() -> dict[str, Callable]:
    memory = {}

    def store(key: str, value: Any):
        memory[key] = value

    def recall(key: str) -> Any:
        value = memory.get(key)
        return value if value else "Memory not found"

    return {"store": store, "recall": recall}


def main() -> None:
    print("\ntesting mage_counter...")
    call_c = mage_counter()
    for i in range(6):
        print(f"call {i + 1} = {call_c()}")
    print("\ntesting spell_accumulator...")
    power_a = spell_accumulator(10)
    for i in range(1, 10):
        print(f"given power : {i}, total result : {power_a(i)}")
    print("\ntesting enchantment_factory...")
    enchanter = enchantment_factory("Flaming")
    print(enchanter("sword"))
    print(enchanter("shield"))
    print("\ntesting memory_vault...")
    vault = memory_vault()
    store_f = vault["store"]
    recall_f = vault["recall"]
    print("saving data through store function...")
    store_f("weapon", "sword")
    store_f("health", 15)
    store_f("is_alive", True)
    print(
        f"recalled data:...\nweapon: {recall_f('weapon')}\nhealth: "
        f"{recall_f('health')}\n"
        f"is_alive: {recall_f('is_alive')}"
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"catched a {type(e).__name__}: {e}")
