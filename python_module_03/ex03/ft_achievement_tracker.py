def prof_run(data):
    """
    Displays the raw achievement sets for each player.

    Args:
        data (list): A list containing three Sets of strings, representing
                     the achievements of Alice, Bob, and Charlie respectively.
    """
    alice = data[0]
    bob = data[1]
    charlie = data[2]
    print(f"Player alice achievements: {alice}")
    print(f"Player bob achievements: {bob}")
    print(f"Player charlie achievements: {charlie}\n")


def unique_ach(data):
    """
    Calculates and displays the union of all achievements across all players.

    Demonstrates the Set Union operator (|) to merge distinct items from
    multiple sets into a single collection of unique possibilities.
    """
    alice = data[0]
    bob = data[1]
    charlie = data[2]
    unique_ach = alice | bob | charlie
    print(f"All unique achievements: {unique_ach}")
    print(f"Total unique achievements: {len(unique_ach)}\n")


def common_ach(data):
    """
    Identifies and prints achievements held by EVERY player in the dataset.

    Uses the Set Intersection operator
    (&) chained across all players (A & B & C).
    """
    alice = data[0]
    bob = data[1]
    charlie = data[2]
    common = alice & bob & charlie
    print(f"Common to all players: {common}")


def rare_ach(data):
    """
    Identifies "Rare" achievements held by exactly one player.

    Uses Set Difference (-) and Union (|) logic:
    Rare_Item = My_Items - (Everyone_Else's_Items)

    This isolates items that are exclusive to a single player, effectively
    filtering out any achievement that appears in more than one set.
    """
    alice = data[0]
    bob = data[1]
    charlie = data[2]
    alice_rare = alice - (bob | charlie)
    bob_rare = bob - (alice | charlie)
    charlie_rare = charlie - (bob | alice)
    rares = alice_rare | bob_rare | charlie_rare
    print(f"Rare achievements (1 player): {rares}\n")


def sp_commons(data):
    """
    Performs pairwise comparisons to find overlaps between
    specific pairs of players
    (Alice vs Bob, Alice vs Charlie, etc.).
    """
    alice = data[0]
    bob = data[1]
    charlie = data[2]
    ab = alice & bob
    ac = alice & charlie
    bc = bob & charlie
    print(f"Alice vs Bob: {ab}")
    print(f"Alice vs charlie: {ac}")
    print(f"Bob vs charlie: {bc}\n")


def sp_uniques(data):
    """
    Identifies achievements unique to a specific player
    when compared against ALL others.

    If a player has no unique achievements, it defaults to printing "nothing".
    """
    alice = data[0]
    bob = data[1]
    charlie = data[2]
    ar = alice - (bob | charlie) or "nothing"
    br = bob - (alice | charlie) or "nothing"
    cr = charlie - (bob | alice) or "nothing"
    print(f"Alice unique: {ar}")
    print(f"Bob unique: {br}")
    print(f"charlie unique: {cr}")


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    data = [{'first_kill', 'level_10', 'treasure_hunter', 'speed_demon'},
            {'first_kill', 'level_10', 'boss_slayer', 'collector'},
            {'level_10', 'treasure_hunter', 'boss_slayer',
                'speed_demon', 'perfectionist'}]
    prof_run(data)
    print("=== Achievement Analytics ===")
    unique_ach(data)
    common_ach(data)
    rare_ach(data)
    sp_commons(data)
    sp_uniques(data)
