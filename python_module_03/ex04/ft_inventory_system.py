def players_inventory(data):
    """
    Displays a detailed inventory report for all players.

    Iterates through nested dictionaries to calculate total value,
    item counts, and category breakdowns. Prints formatted results
    sorted by insertion order.
    """
    alice = data["alice"]["items"]
    bob = data["bob"]["items"]
    print("=== Alice's Inventory ===")
    total = 0
    count = 0
    ctg = []
    for name, al in alice.items():
        print(
            f"{name} ({al['type']}, {al['rarity']}): {al['quantity']}x",
            end="")
        print(f" @ {al['unit_price']} gold each = ", end="")
        print(f"{al['quantity'] * al['unit_price']} gold")
        total += al['quantity'] * al['unit_price']
        ctg.append({"cat": al['type'], "qu": al["quantity"]})
        count += al["quantity"]
    print("\n", end="")
    print(f"Inventory value: {total} gold")
    print(f"Item count: {count} items")
    print("Categories ", end="")
    for ct in ctg:
        if ct["cat"] != "armor":
            print(f"{ct['cat']}({ct['qu']})", end=", ")
        else:
            print(f"{ct['cat']}({ct['qu']})\n")

    print("=== Bob's Inventory ===")
    count = 0
    total = 0
    ctgb = []
    for name, bo in bob.items():
        print(
            f"{name} ({bo['type']}, {bo['rarity']}): {bo['quantity']}x",
            end="")
        print(
            f" @ {bo['unit_price']} gold each = ")
        print(f"{bo['quantity'] * bo['unit_price']} gold")
        ctgb.append({"cat": bo['type'], "qu": bo["quantity"]})
        count += bo["quantity"]
        total += bo['quantity'] * bo['unit_price']
    print("\n", end="")
    print(f"Inventory value: {total} gold")
    print(f"Item count: {count} items")
    print("Categories ", end="")
    for ct in ctgb:
        if ct["cat"] != "armor":
            print(f"{ct['cat']}({ct['qu']})", end=", ")
        else:
            print(f"{ct['cat']}({ct['qu']})")


def transaction_sim(data, item, q):
    """
    Simulates a transfer of items between Alice and Bob.

    Handles the edge case where the receiver does not yet possess the item
    by using .update() to clone the item's metadata (type, rarity, price)
    before adjusting the quantity.

    Args:
        data (dict): The main game state dictionary.
        item (str): The key name of the item to transfer.
        q (int): The quantity to move.
    """
    print(f"=== Transaction: Alice gives Bob {q} {item}s ===")
    alice = data["alice"]["items"]
    bob = data["bob"]["items"]
    if not bob.get(item):
        bob[item] = {}
        bob[item].update(alice[item])
        bob[item]["quantity"] = 0

    bob[item]["quantity"] = bob[item]["quantity"] + q
    alice[item]["quantity"] = alice[item]["quantity"] - q
    print("Transaction successful!\n")

    print("=== Updated Inventories ===")
    print(f"Alice potions: {alice[item]['quantity']}")
    print(f"Bob potions: {bob[item]['quantity']}\n")


def analyze_inv(data):
    """
    Calculates and prints high-level statistics for the game state.

    Determines the "Most Valuable Player" (highest total gold value)
    and the "Hoarder" (highest total item count) using ternary logic.
    """
    alice = data["alice"]["items"]
    bob = data["bob"]["items"]
    atl = {"value": 0, "count": 1}
    btl = {"value": 0, "count": 1}
    altc = 0
    botc = 0
    rarest = []
    for name, al in alice.items():
        atl["value"] += al['quantity'] * al['unit_price']
        atl["count"] += 1
        rarest.append(name) if al['rarity'] == "rare" else ""
        altc += al["quantity"]
    for name, bo in bob.items():
        btl["value"] += bo['quantity'] * bo['unit_price']
        btl["count"] += 1
        rarest.append(name) if bo['rarity'] == "rare" else ""
        botc += bo["quantity"]
    mvp = "alice" if atl["value"] > btl["value"] else "bob"
    t = atl["value"] if atl["value"] > btl["value"] else btl["value"]
    most_v = altc if altc > botc else botc
    most = "alice" if altc > botc else "bob"
    print(f"Most valuable player: {mvp} ({t} gold)")
    print(f"Most items: {most} ({most_v} items)")

    print(f"Rarest items: {', '.join(rarest)}")


if __name__ == "__main__":
    print("=== Player Inventory System ===\n")
    data_set = {
        "alice": {
            "items": {
                "sword": {
                    "type": "weapon",
                    "rarity": "rare",
                    "quantity": 1,
                    "unit_price": 500
                    },
                "potion": {
                    "type": "consumable",
                    "rarity": "common",
                    "quantity": 5,
                    "unit_price": 50
                    },
                "shield": {
                    "type": "armor",
                    "rarity": "uncommon",
                    "quantity": 1,
                    "unit_price": 200
                    }
            }
        },
        "bob": {
            "items": {
                "magic_ring": {
                    "type": "consumable",
                    "rarity": "rare",
                    "quantity": 1,
                    "unit_price": 400
                },
                "shield": {
                    "type": "armor",
                    "rarity": "uncommon",
                    "quantity": 1,
                    "unit_price": 200
                    }
            }
        }
    }
    players_inventory(data_set)
    print("")
    transaction_sim(data_set, "potion", 2)
    analyze_inv(data_set)
