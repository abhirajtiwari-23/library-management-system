# Library Management System

A console-based Library Management System built with **Python** and **SQLite**.
Demonstrates OOP design, database schema design (foreign keys, joins), and CRUD
operations — built to align with core CS coursework (DBMS, OOP, SDLC).

## Features
- Add / remove / search / list books (tracks total vs. available copies)
- Add / list members
- Issue a book to a member and return it later
- View all currently issued (not yet returned) books
- Persistent storage via SQLite — no external database server needed
- Clean separation of concerns: `db.py` (data layer) → `models.py` (OOP business logic) → `main.py` (CLI)

## Tech Stack
- Python 3
- SQLite3 (built into Python's standard library — zero setup)

## How to Run
```bash
python3 main.py
```
A `library.db` file will be created automatically on first run in the same folder.

## Project Structure
```
library-management-system/
├── db.py       # Database connection + schema creation
├── models.py   # Book, Member, Library classes (OOP layer)
├── main.py     # CLI menu / entry point
└── README.md
```

## Example Resume Bullet Points
- Built a full-stack Library Management System in Python using SQLite, implementing
  CRUD operations, foreign-key relationships, and transactional issue/return logic.
- Designed a normalized 3-table relational schema (books, members, transactions) and
  implemented an OOP data-access layer to decouple business logic from SQL queries.
- Applied SDLC principles by structuring the project into distinct data, logic, and
  presentation layers for maintainability.

## Possible Extensions (if you want to go further)
- Add a Tkinter or Flask front-end instead of the console menu
- Add fine calculation for overdue returns
- Add user authentication (admin vs. member roles)
