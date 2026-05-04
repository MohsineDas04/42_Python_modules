def run_tests():
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")
    try:
        print("CRISIS ALERT: Attempting access to 'lost_archive.txt'...")
        with open("lost_archive.txt", "r") as la:
            rs = la.read()
            print("SUCCESS:" + rs)
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
    finally:
        print("STATUS: Crisis handled, system stable\n")
    try:
        print("CRISIS ALERT: Attempting access to 'classified_vault.txt'...")
        with open("classified_vault.txt") as cv:
            rs = cv.read()
            print("SUCCESS:" + rs)
    except PermissionError:
        print("Security protocols deny access")
    finally:
        print("STATUS: Crisis handled, security maintained\n")
    try:
        print("ROUTINE ACCESS: Attempting access to 'standard_archive.txt'...")
        with open("standard_archive.txt", "r") as sa:
            print(f"SUCCESS: Archive recovered - ''{sa.read()}''")
    except (FileNotFoundError, PermissionError):
        print("RESPONSE: Archive not found/security protocols denied access")
    finally:
        print("STATUS: Normal operations resumed\n")
    print("All crisis scenarios handled successfully. Archives secure.")


run_tests()
