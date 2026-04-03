import hashlib
import json
import time
import os
from datetime import datetime, UTC

CHAIN_FILE = "chain.json"

# HASHING
def sha256(data):
    return hashlib.sha256(data.encode()).hexdigest()


def canonical(entry):
    return json.dumps({
        "index": entry["index"],
        "timestamp": entry["timestamp"],
        "eventType": entry["eventType"],
        "description": entry["description"],
        "metadata": entry["metadata"],
        "prevHash": entry["prevHash"],
    }, sort_keys=True)


def compute_hash(entry):
    return sha256(canonical(entry))

# SAFE FILE HANDLING
def load_chain():
    if not os.path.exists(CHAIN_FILE):
        return []

    try:
        with open(CHAIN_FILE, "r") as f:
            return json.load(f)

    except json.JSONDecodeError:
        print("\n🚨 CRITICAL: Log file corrupted!")
        return None   # important change


def save_chain(chain):
    with open(CHAIN_FILE, "w") as f:
        json.dump(chain, f, indent=2)


def get_file_hash():
    if not os.path.exists(CHAIN_FILE):
        return None
    with open(CHAIN_FILE, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

# ADD ENTRY
def add_entry(eventType, description, user="system", ip="-", resource="-", severity="INFO"):
    chain = load_chain()

    if chain is None:
        print("⚠ Cannot append: chain is corrupted")
        return

    prev_hash = "0" * 64 if not chain else chain[-1]["hash"]

    entry = {
        "index": len(chain),
        "timestamp": datetime.now(UTC).isoformat(),
        "eventType": eventType.upper(),
        "description": description,
        "metadata": {
            "user": user,
            "ip": ip,
            "resource": resource,
            "severity": severity
        },
        "prevHash": prev_hash,
        "hash": None,
        "tampered": False
    }

    entry["hash"] = compute_hash(entry)
    chain.append(entry)

    save_chain(chain)
    print(f"[+] Entry #{entry['index']} added")

# VERIFY CHAIN
def verify_chain():
    chain = load_chain()

    if chain is None:
        return ["CHAIN FILE CORRUPTED"]

    issues = []
    prev_expected = "0" * 64

    for i, entry in enumerate(chain):
        entry["tampered"] = False

        if entry["prevHash"] != prev_expected:
            issues.append(f"Entry {i}: prevHash mismatch")
            entry["tampered"] = True

        recomputed = compute_hash(entry)
        if recomputed != entry["hash"]:
            issues.append(f"Entry {i}: hash mismatch")
            entry["tampered"] = True

        prev_expected = entry["hash"]

    save_chain(chain)
    return issues


# MONITOR MODE
def monitor(interval=3):
    print("[*] Full monitoring started (CTRL+C to exit)\n")

    last_hash = get_file_hash()

    try:
        with open("system.log", "r") as f:
            f.seek(0, os.SEEK_END)

            while True:
                # Read new log lines
                line = f.readline()
                if line:
                    add_entry("LOG", line.strip())
                    
                # has bug of alerint when  added something from system log.
                # Check file tampering
                current_hash = get_file_hash()
                if current_hash != last_hash:
                    print("\n🚨 FILE MODIFIED")
                    last_hash = current_hash

                # Verify chain
                issues = verify_chain()
                if issues:
                    print("\n⚠ CHAIN COMPROMISED!")
                else:
                    print("[✓] Chain intact")

                time.sleep(interval)

    except KeyboardInterrupt:
        print("\n[!] Monitor stopped safely\n")

# VIEW LOGS
def view_logs():
    chain = load_chain()

    if not chain:
        print("No logs found.")
        return

    for entry in chain:
        print("\n" + "="*50)
        print(f"Index      : {entry['index']}")
        print(f"Time       : {entry['timestamp']}")
        print(f"Event      : {entry['eventType']}")
        print(f"Description: {entry['description']}")
        print(f"User       : {entry['metadata']['user']}")
        print(f"Severity   : {entry['metadata']['severity']}")
        print(f"PrevHash   : {entry['prevHash'][:25]}...")
        print(f"Hash       : {entry['hash'][:25]}...")
        print(f"Tampered   : {entry['tampered']}")
    print("\n" + "="*50)


# RESET
def reset_chain():
    if os.path.exists(CHAIN_FILE):
        os.remove(CHAIN_FILE)
    print("[+] Chain reset complete")


# MAIN
def main():
    while True:
        print("""
=== SecureChain ===
1. Add Log
2. Verify Chain
3. Monitor Mode
4. View Logs
5. Reset Chain
6. Exit
""")

        choice = input("Select: ").strip()

        if choice == "1":
            add_entry(
                input("Event Type: "),
                input("Description: "),
                input("User: "),
                input("IP: "),
                input("Resource: "),
                input("Severity: ")
            )

        elif choice == "2":
            issues = verify_chain()
            if not issues:
                print("[✓] Chain secure")
            else:
                print("⚠ Issues detected:")
                for i in issues:
                    print("-", i)

        elif choice == "3":
            monitor()

        elif choice == "4":
            view_logs()

        elif choice == "5":
            reset_chain()

        elif choice == "6":
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()