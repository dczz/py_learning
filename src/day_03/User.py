from day_03.Database import Database

class User:

    def __init__(self, id: str, name: str):
        self.id = id
        self.name = name
        pass

    @classmethod
    def select_by_id(cls, id_: str) -> 'User|None':
        rows = Database.execute_sql(sql=f"SELECT * FROM user WHERE id = '{id_}'", commit=False)
        if rows:
            record = rows[0]
            return cls(id=record[0], name=record[1])
        else:
            return None

    def save(self):
        row_count = Database.execute_sql(sql=f"INSERT INTO user (id, name) VALUES ('{self.id}', '{self.name}')",
                                         commit=True)
        print(f"{row_count}行记录被影响")
