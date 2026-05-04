import sys

std = sys.stdout
alert = sys.stderr


def prog_run(id, report):
    std.write(f"\n[STANDARD] Archive status from {id}: {report}\n")
    alert.write("[ALERT] System diagnostic: Communication channels verified\n")
    std.write("[STANDARD] Data transmission complete\n")


print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
id = input("Input Stream active. Enter archivist ID: ")
report = input("Input Stream active.  Enter status report: ")
prog_run(id, report)
print("\nThree-channel communication test successful.")
