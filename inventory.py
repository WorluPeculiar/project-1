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
