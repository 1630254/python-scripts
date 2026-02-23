This repository contains a curated collection of python scripts examples—ranging from practice exercises to production‑ready utilities. These scripts are designed to support system administrators and DevOps professionals in their day‑to‑day operations, helping automate routine tasks, streamline workflows, and significantly reduce manual effort.


# Python Script Collection

- **`system_health.py`** – A robust Python script that accepts user‑defined CPU, disk, and memory thresholds, retrieves real‑time system metrics via **psutil**, compares them against the thresholds, and prints a clear status report to the terminal.  

- **`log_analyzer.py`** – A versatile Python script that reads application or system log files, identifies and counts **INFO**, **WARNING**, and **ERROR** messages, prints a concise summary to the terminal, and writes the results to an output file.  

- **`log_analyzer_oop.py`** – An object‑oriented enhancement of `log_analyzer.py`, refactored into a **class‑based architecture** for modularity, scalability, and cleaner code organization.  

- **`log_analyzer_cli.py`** – A command‑line driven Python script that accepts `--file` and `--out` paths, optionally filters logs by `--level` (e.g., **ERROR**), and generates a summary that is both printed to the terminal and saved to an output file.  


