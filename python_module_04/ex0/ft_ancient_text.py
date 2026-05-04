def run_prog():
    try:
        print("Accessing Storage Vault: ancient_fragment.txt")
        ancient = open("ancient_fragment.txt", "r")
        print("Connection established...\n")
        content = ancient.read()
        print("RECOVERED DATA:")
        print(content, end="\n\n")
        ancient.close()
    except FileNotFoundError:
        print("ERROR: Storage vault not found. Run data generator first.")
        return
    if ancient.closed:
        print("Data recovery complete. Storage unit disconnected.")
    else:
        print("Data recovery complete. though storage unit isn't closed !!")


if __name__ == "__main__":
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    run_prog()
