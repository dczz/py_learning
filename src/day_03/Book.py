from typing import Optional

from day_03.Database import Database


class Book:

    def __init__(self, id: str, title: str, author: str, is_borrow: bool = False, borrow_id: Optional[str] = None):
        self.id = id
        self.title = title
        self.author = author
        self.is_borrow = is_borrow
        self.borrow_id = borrow_id
        pass

    @classmethod
    def select_by_id(cls, id_: str) -> 'Book|None':
        rows = Database.execute_sql(sql=f"SELECT * FROM book WHERE id = '{id_}'", commit=False)
        if rows:
            record = rows[0]
            return cls(id=record[0], title=record[1], author=record[2], is_borrow=(True if record[3]==1 else False), borrow_id=record[4])
        else:
            return None

    def save(self):
        row_count = Database.execute_sql(
            sql=f"INSERT INTO book (id, title,author) VALUES ('{self.id}', '{self.title}', '{self.author}')",
            commit=True)
        print(f"{row_count}行记录被影响")

    def update(self, is_borrow: bool, borrow_id: str):
        row_count = Database.execute_sql(
            sql=f"UPDATE book SET is_borrow = {1 if is_borrow else 0}, borrow_id = '{borrow_id}' WHERE id = '{self.id}'",
            commit=True)
        print(f"{row_count}行记录被影响")
