# Contact Book

A menu-driven command-line contact book written in Python that persists contacts in a local JSON file between runs.

## Features

- **Add, List, Search, Edit, Delete:** Full contact management through an interactive terminal menu.
- **Partial Name Search:** Case-insensitive substring search (e.g., searching `"kar"` matches `"Karthik"`).
- **JSON Persistence:** Automatically saves changes to `contacts.json` in the script directory after every add, edit, or delete.
- **Graceful Recovery:** Starts with an empty contact book without crashing if `contacts.json` is missing, unreadable, or contains broken JSON.

## How to Run

Requires Python 3.10+ (uses only the Python standard library).

```bash
python contact_book.py
