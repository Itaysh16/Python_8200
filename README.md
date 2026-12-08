# Python 8200 Preparation & Projects 🚀

Welcome to my repository! This repository documents my journey and practical projects as an 11th-grade student preparing for advanced software and cyber roles in IDF Unit 8200.

---

## 📂 Repository Overview & Journey
Before diving into full applications, this repository tracks my core foundational learning in Python and computer science:
* **Python Fundamentals:** Mastering syntax, control flow, functions, dictionaries, and error handling.
* **Data Structures & Algorithms (DSA):** Practicing algorithms and problem-solving (including LeetCode challenges) to build strong computational thinking.
* **Development Environment:** Working with Linux/WSL, Bash scripting, Git version control, and Visual Studio Code configuration.

---

## 🛠️ Featured Project: Terminal-Based Task Manager (Project 1)

A robust, object-oriented command-line interface (CLI) task management system built in Python. This application allows users to efficiently organize, track, and persist their daily tasks.

### ✨ Key Features
* **Object-Oriented Design:** Clean architecture utilizing `Task` and `TaskManager` classes for high modularity and separation of concerns.
* **Persistent Storage:** Automatically saves and loads tasks using **JSON format** (UTF-8 encoded), ensuring data is retained between sessions.
* **Interactive CLI Loop:** A user-friendly command-line menu allowing users to add tasks, view a numbered checklist, update task statuses, and delete items.
* **Robust Validation:** Built-in error handling and bounds validation to prevent crashes from invalid user inputs or missing files.

### 🚀 How to Run
1. Ensure you have Python installed on your system.
2. Clone the repository and navigate to the project directory.
3. Run the application script in your terminal:
   ```bash
   python "The Big Project 1 todo.py"
   ```

---

## 📊 Featured Project: Web Server Access Log Analyzer (Project 2)

A command-line Python tool for parsing web server access logs, aggregating traffic metrics, flagging suspicious IP activity, and exporting structured JSON reports.

### ✨ Key Features
* **Regex Parsing & Streaming:** Uses compiled regular expressions and a `yield` generator to parse log lines efficiently and skip malformed entries.
* **Parameter Aggregation:** Counts occurrences across IPs, minutes, timestamps, HTTP methods, paths, and status codes using `collections.Counter`.
* **Suspicious Activity Detection:** Flags IP addresses based on per-minute request bursts and HTTP error thresholds (`401`, `403`, `404`, `500`).
* **CLI & Input Validation:** Supports positional `log_file` and optional `--top` arguments via `argparse`, with validation for `--top > 0` and clean `FileNotFoundError` handling.
* **JSON Report Export:** Builds a structured summary report and saves it to `sample_report.json`.

### 🚀 How to Run
Run with the default `--top` value (`3`):
```bash
python "The_Big_Project 2.py" sample_access.log
```