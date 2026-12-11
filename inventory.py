import csv
import json


def load_servers(filename):
    """Load server records from a JSON file."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            servers = json.load(file)

        return servers

    except FileNotFoundError:
        print(f"Error: {filename} was not found.")
        return None


def count_servers(servers):
    """Count how many servers are running and stopped."""
    running = 0
    stopped = 0

    for server in servers:
        if server["status"] == "running":
            running += 1
        elif server["status"] == "stopped":
            stopped += 1

    return running, stopped


def find_missing_owner(servers):
    """Return the names of servers without an owner tag."""
    missing_owner = []

    for server in servers:
        tags = server.get("tags", {})

        if "owner" not in tags:
            missing_owner.append(server["name"])

    return missing_owner


def find_high_cpu(servers):
    """Return servers using 80% CPU or more."""
    high_cpu = []

    for server in servers:
        if server["cpu"] >= 80:
            high_cpu.append(server)

    return high_cpu


def save_report(high_cpu, filename):
    """Save high-CPU servers to a CSV report."""
    fieldnames = ["name", "env", "status", "cpu"]

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for server in high_cpu:
            writer.writerow({
                "name": server["name"],
                "env": server["env"],
                "status": server["status"],
                "cpu": server["cpu"]
            })


def main():
    """Run the server inventory report."""
    servers = load_servers("servers.json")

    if servers is None:
        return

    running, stopped = count_servers(servers)
    missing_owner = find_missing_owner(servers)
    high_cpu = find_high_cpu(servers)

    print(f"Servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")
    print(f"Missing owner tag: {', '.join(missing_owner)}")
    print(f"High CPU (80%+): {', '.join(server['name'] for server in high_cpu)}")

    save_report(high_cpu, "report.csv")
    print("Report saved to report.csv")


if __name__ == "__main__":
    main()
