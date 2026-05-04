def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    sorted_data = sorted(artifacts, key=lambda c: c["power"], reverse=True)
    return sorted_data


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    filtered_data = list(
        filter(lambda mage: mage["power"] >= min_power, mages)
    )
    return filtered_data


def spell_transformer(spells: list[str]) -> list[str]:
    transformed_spells = list(map(lambda c: "* " + c + " *", spells))
    return transformed_spells


def mage_stats(mages: list[dict]) -> dict:
    most_powerful = max(mages, key=lambda m: m["power"])
    least_powerful = min(mages, key=lambda m: m["power"])
    total_power = sum(map(lambda m: m["power"], mages))
    return {
        "max_power": most_powerful["power"],
        "min_power": least_powerful["power"],
        "avg_power": round(total_power / len(mages), 2),
    }


if __name__ == "__main__":
    try:
        artifacts = [
            {"name": "Wind Cloak", "power": 77, "type": "weapon"},
            {"name": "Storm Crown", "power": 109, "type": "relic"},
            {"name": "Water Chalice", "power": 101, "type": "relic"},
            {"name": "Fire Staff", "power": 69, "type": "relic"},
        ]
        print("Testing artifact sorter...")

        sorted_artifacts = artifact_sorter(artifacts)
        i = 1
        for ar in sorted_artifacts:
            print(f"at {i} comes {ar['name']} with {ar['power']} power")
            i += 1

        print("\npower_filter...")
        mages = [
            {"name": "Jordan", "power": 69, "element": "ice"},
            {"name": "Storm", "power": 81, "element": "wind"},
            {"name": "Phoenix", "power": 79, "element": "light"},
            {"name": "Nova", "power": 70, "element": "wind"},
            {"name": "Nova", "power": 67, "element": "water"},
        ]
        filtered_artifacts = power_filter(mages, 70)
        print("* " + " * ".join(ar["name"] for ar in filtered_artifacts))
        print("\nspell_transformer...")
        spells = ["shield", "blizzard", "meteor", "freeze"]
        transformed_spells = spell_transformer(spells)
        print("\n".join(spell for spell in transformed_spells))
        print("\nmage_stats(mages)...")
        stats = mage_stats(mages)
        print(
            f"Most powerful: {stats['max_power']}\n"
            f"least powerful: {stats['min_power']}\n"
            f"Average power: {stats['avg_power']}\n"
        )
    except Exception as e:
        print(f"catched a {type(e).__name__}: \n{e}")
