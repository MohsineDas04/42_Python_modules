import sys


if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    argss = sys.argv
    argc = len(argss)
    if argc < 2:
        print("No scores provided. ", end="")
        print("Usage: python3 ft_score_analytics.py <score1> <score2> ...")
    else:
        args = []
        for a in argss[1:]:
            try:
                args.append(int(a))
            except Exception:
                print(f"Oops! {a} isn't valid")
        print(f"Scores processed: {argss[1:]}")
        print("==================")
        print(f'Total players: {len(args)}', end="\n\n")
        print("==================")
        print(f"Total score: {sum(args)}", end="\n\n")
        print("==================")
        print(f"Average score: {sum(args) / (len(args))}", end="\n\n")
        print("==================")
        print(f"High score: {max(args)}", end="\n\n")
        print("==================")
        print(f"Low score: {min(args)}", end="\n\n")
        print("==================")
        print(f"Score range: {max(args) - min(args)}", end="\n\n")
