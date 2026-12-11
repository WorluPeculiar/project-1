# Server Report

A beginner Python project that reads a server inventory from `servers.json`, checks server status, identifies servers without an owner tag, flags high CPU usage, and saves the flagged servers to `report.csv`.

## Requirements

- Python 3.10 or newer
- No third-party packages are required.

## Project files

- `servers.json` — sample server inventory data.
- `inventory.py` — loads, analyses and reports on the server inventory.
- `report.csv` — generated report containing servers with CPU usage of 80% or higher.

## How to run

1. Open this folder in VS Code or a terminal.
2. Make sure `servers.json` is in the same folder as `inventory.py`.
3. Run:

```bash
python inventory.py
```

The script prints the number of servers, running and stopped counts, servers missing an owner tag, and servers with high CPU usage. It then creates or replaces `report.csv`.

## Expected output

```text
Servers: 7
Running: 5
Stopped: 2
Missing owner tag: web-03, cache-01
High CPU (80%+): web-01, cache-01
Report saved to report.csv
```
