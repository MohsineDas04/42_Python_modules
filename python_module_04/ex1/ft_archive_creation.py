def file_creation():
    print("Initializing new storage unit: new_discovery.txt")
    c1 = "New quantum algorithm discovered"
    c2 = " Efficiency increased by 347%"
    c3 = "{[}ENTRY 003{]} Archived by Data Archivist trainee"
    fl = open("new_discovery.txt", "w")
    print("Storage unit created successfully...\n")
    fl.write(f"{c1}\n")
    print(f"{'[}ENTRY 001{]'} {c1}")
    fl.write(f"{c2}\n")
    print(f"{'[}ENTRY 002{]'} {c2}")
    fl.write(f"{c3}\n")
    print(f"{'[}ENTRY 003{]'} {c3}\n")
    print("Data inscription complete. Storage unit sealed.")
    print(f"Archive '{fl.name}' ready for long-term preservation.")
    fl.close()


if __name__ == "__main__":
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    file_creation()
