import sqlite3
class Library:
    def __init__(self, db):
        self.con = sqlite3.connect(db)
        self.cur = self.con.cursor()
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS library(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                year TEXT NOT NULL,
                issued TEXT NOT NULL,
                student TEXT NOT NULL,
                date TEXT NOT NULL
            )
        """)
        self.con.commit()

    def fetch_all(self):
        return self.cur.execute("SELECT * FROM library").fetchall()

    def add_book(self, title, author, year, issued, student, date):
        self.cur.execute(
            "INSERT INTO library(title, author, year, issued, student, date) VALUES(?,?,?,?,?,?)",
            (title, author, year, issued, student, date)
        )
        self.con.commit()

    def issue_book(self, book_id, student_name):
        self.cur.execute(
            "UPDATE library SET issued = ?, student = ? WHERE id = ?",
            ("Yes", student_name, book_id)
        )
        self.con.commit()

    def return_book(self, book_id):
        self.cur.execute(
            "UPDATE library SET issued = ?, student = ? WHERE id = ?",
            ("No", "", book_id)
        )
        self.con.commit()

    def delete_book(self, book_id):
        self.cur.execute("DELETE FROM library WHERE id = ?", (book_id,))
        self.con.commit()

    def search(self, keyword):
        query = "SELECT * FROM library WHERE title LIKE ? OR author LIKE ?"
        return self.cur.execute(query, (f"%{keyword}%", f"%{keyword}%")).fetchall()
