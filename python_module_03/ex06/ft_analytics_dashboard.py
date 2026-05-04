def dem_list(data):
    print("=== List Comprehension Examples ===")
    high_scorers = [v["level"] for v in data if v["level"] > 2000]
    doubled = [v["level"] * 2 for v in data]
    active = [v["name"] for v in data if v["status"] == "active"]
    print(f"High scorers: {high_scorers}")
    print(f"Scores doubled: {doubled}")
    print(f"Active players: {active}\n")


def dem_dict(dicti):
    print("=== Dict Comprehension Examples ===")
    scores = {n: v["score"] for n, v in dicti.items()}
    categories = {
        "high": sum(1 for v in dicti.values() if v["score"] > 2000),
        "medium": sum(1 for v in dicti.values() if 2000 > v["score"] >= 1200),
        "low": sum(1 for v in dicti.values() if v["score"] < 1200),
    }
    ach_count = {n: len(v["achievements"]) for n, v in dicti.items()}
    print(f"Player scores: {scores}")
    print(f"Score categories: {categories}")
    print(f"Achievement counts: {ach_count}\n")


def dem_set(sett):
    print("=== Set Comprehension Examples ===")
    unique_n = {n for n in sett.keys()}
    unique_ach = {v["achievement"] for v in sett.values()}
    active = {v["region"] for v in sett.values()}
    scores = {v["score"] for v in sett.values()}
    detail = {n: v["score"] for n, v in sett.items()}
    print(f"Unique players: {unique_n}")
    print(f"Unique achievements: {unique_ach}")
    print(f"Active regions: {active}\n")
    print("=== Combined Analysis ===")
    print(f"Total players: {len(unique_n)}")
    print(f"Total unique achievements: {len(unique_ach)}")
    print(f"Average score: {(sum(scores) / len(scores)):.2f}")
    top_performer = max(detail, key=detail.get)
    max_score = max(scores)
    print(f"Top performer : {top_performer} ({max_score} points)")


if __name__ == "__main__":
    print("=== Game Analytics Dashboard ===\n")
    list_data = [
        {"name": "alice", "level": 2300, "status": "active"},
        {"name": "bob", "level": 1988, "status": "active"},
        {"name": "charlie", "level": 2001, "status": "inactive"},
        {"name": "freiya", "level": 1520, "status": "active"},
        {"name": "dounya", "level": 3100, "status": "inactive"},
    ]
    dem_list(list_data)
    dict_data = {
        "alice": {
            "score": 2500,
            "status": "active",
            "achievements": ["First Blood", "Rampage", "First Blood"],
        },
        "bob": {"score": 1100, "status": "inactive",
                "achievements": ["survivor"]},
        "charlie": {
            "score": 2150,
            "status": "active",
            "achievements": ["Iron Wall", "Survivor", "Iron Wall"],
        },
        "diana": {
            "score": 3000,
            "status": "active",
            "achievements": ["Godlike", "Legendary"],
        },
        "eve": {
            "score": 900,
            "status": "active",
            "achievements": ["Team Player", "Team Player"],
        },
        "frank": {"score": 1800, "status": "inactive", "achievements": []},
    }
    dem_dict(dict_data)
    set_data = {
        "alice": {"achievement": "firstkill",
                  "region": "north", "score": 2500},
        "bob": {"achievement": "level_10", "region": "east", "score": 1582},
        "diana": {"achievement": "boss_player",
                  "region": "central", "score": 3102},
    }
    dem_set(set_data)
