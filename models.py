"""
models.py
Object-oriented layer that wraps database operations for the
Library Management System. Each class is responsible for one
entity: Book, Member, or the Library (which coordinates both).
"""

from datetime import date
from db import get_connection


class Book:
    def __init__(self, book_id, title, author, isbn, total_copies, available):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.isbn = isbn
        self.total_copies = total_copies
        self.available = available

    def __str__(self):
        status = f"{self.available}/{self.total_copies} available"
        return f"[{self.book_id}] '{self.title}' by {self.author} (ISBN: {self.isbn}) - {status}"


class Member:
    def __init__(self, member_id, name, email):
        self.member_id = member_id
        self.name = name
        self.email = email

    def __str__(self):
        return f"[{self.member_id}] {self.name} <{self.email}>"


class Library:
    """Coordinates all book/member/transaction operations."""

    # ---------- Book operations ----------

    def add_book(self, title, author, isbn, copies=1):
        conn = get_connection()
        cur = conn.cursor()
        try:
            cur.execute(
                "INSERT INTO books (title, author, isbn, total_copies, available) "
                "VALUES (?, ?, ?, ?, ?)",
                (title, author, isbn, copies, copies),
            )
            conn.commit()
            return cur.lastrowid
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    def remove_book(self, book_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM books WHERE book_id = ?", (book_id,))
        conn.commit()
        rows_deleted = cur.rowcount
        conn.close()
        return rows_deleted > 0

    def search_books(self, keyword):
        conn = get_connection()
        cur = conn.cursor()
        like = f"%{keyword}%"
        cur.execute(
            "SELECT book_id, title, author, isbn, total_copies, available "
            "FROM books WHERE title LIKE ? OR author LIKE ? OR isbn LIKE ?",
            (like, like, like),
        )
        rows = cur.fetchall()
        conn.close()
        return [Book(*row) for row in rows]

    def list_books(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT book_id, title, author, isbn, total_copies, available FROM books")
        rows = cur.fetchall()
        conn.close()
        return [Book(*row) for row in rows]

    # ---------- Member operations ----------

    def add_member(self, name, email):
        conn = get_connection()
        cur = conn.cursor()
        try:
            cur.execute(
                "INSERT INTO members (name, email) VALUES (?, ?)", (name, email)
            )
            conn.commit()
            return cur.lastrowid
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    def list_members(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT member_id, name, email FROM members")
        rows = cur.fetchall()
        conn.close()
        return [Member(*row) for row in rows]

    # ---------- Transaction operations (issue / return) ----------

    def issue_book(self, book_id, member_id):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT available FROM books WHERE book_id = ?", (book_id,))
        row = cur.fetchone()
        if row is None:
            conn.close()
            raise ValueError("Book not found.")
        if row[0] <= 0:
            conn.close()
            raise ValueError("No copies available to issue.")

        cur.execute(
            "INSERT INTO transactions (book_id, member_id, issue_date, return_date) "
            "VALUES (?, ?, ?, NULL)",
            (book_id, member_id, str(date.today())),
        )
        cur.execute(
            "UPDATE books SET available = available - 1 WHERE book_id = ?", (book_id,)
        )
        conn.commit()
        txn_id = cur.lastrowid
        conn.close()
        return txn_id

    def return_book(self, txn_id):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            "SELECT book_id, return_date FROM transactions WHERE txn_id = ?", (txn_id,)
        )
        row = cur.fetchone()
        if row is None:
            conn.close()
            raise ValueError("Transaction not found.")
        book_id, return_date = row
        if return_date is not None:
            conn.close()
            raise ValueError("This book has already been returned.")

        cur.execute(
            "UPDATE transactions SET return_date = ? WHERE txn_id = ?",
            (str(date.today()), txn_id),
        )
        cur.execute(
            "UPDATE books SET available = available + 1 WHERE book_id = ?", (book_id,)
        )
        conn.commit()
        conn.close()
        return True

    def list_active_transactions(self):
        """Books currently issued (not yet returned)."""
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT t.txn_id, b.title, m.name, t.issue_date
            FROM transactions t
            JOIN books b ON t.book_id = b.book_id
            JOIN members m ON t.member_id = m.member_id
            WHERE t.return_date IS NULL
        """)
        rows = cur.fetchall()
        conn.close()
        return rows
