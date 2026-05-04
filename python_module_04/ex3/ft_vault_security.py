def security_run():
    print("SECURE EXTRACTION:")
    with open("classified_data.txt", "r") as cd:
        print(f"{cd.read()}\n")
    with open("security_protocols.txt", "r") as sp:
        print(f"{sp.read()}")
        print("Vault automatically sealed upon completion\n")
    print("All vault operations completed with maximum security.")


print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
security_run()
