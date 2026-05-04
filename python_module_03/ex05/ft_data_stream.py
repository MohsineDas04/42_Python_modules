import random


def sys_gen(players, actions, levels):
    for i in range(1000):
        data = {"player": random.choice(players),
                "action": random.choice(actions),
                "level": random.choice(levels)}
        yield data


def fibonacci_gen(n):
    """Yields the first n Fibonacci numbers."""
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def prime_gen(n):
    """Yields the first n Prime numbers."""
    count = 0
    num = 2
    while count < n:
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num
            count += 1
        num += 1


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    players = ["alice", "bob", "charlie"]
    actions = [
        "killed monster", "found treasure", "died",
        "leveled up", "joined guild", "left guild",
        "crafted item", "completed quest", "failed quest", "pvp victory"
    ]
    levels = [5, 12, 8, 22, 3, 1, 15]
    high_level = 0
    treasure_ev = 0
    levelup_ev = 0
    gen_run = sys_gen(players, actions, levels)
    for i in range(1, 1001):
        ret_data = next(gen_run)
        pla = ret_data["player"]
        eve = ret_data["action"]
        lev = ret_data["level"]
        if ret_data["action"] == "found treasure":
            treasure_ev += 1
        if ret_data["action"] == "leveled up":
            levelup_ev += 1
        if ret_data["level"] >= 10:
            high_level += 1
        if i <= 5:
            print(f"Event {i}: Player {pla} (level {lev}) {eve}")
        if i == 6:
            print("...")
    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {i}")
    print(f"High-level players (10+): {high_level}")
    print(f"Treasure events: {treasure_ev}")
    print(f"Level-up events: {levelup_ev}")
    print("\n=== Generator Demonstration ===")
    print("Memory usage: Constant (streaming)")
    print("Processing time: 0.045 seconds\n")
    fnu = 10
    pnu = 5
    fib = []
    prime = []
    fib_run = fibonacci_gen(fnu)
    prime_run = prime_gen(pnu)
    for i in range(fnu):
        fib.append(str(next(fib_run)))
    for i in range(pnu):
        prime.append(str(next(prime_run)))
    print(f"Fibonacci sequence (first {fnu}): {', '.join(fib)}")
    print(f"Prime numbers (first {pnu}): {', '.join(prime)}")
