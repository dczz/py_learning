from mysql.connector import pooling


class Database:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, *args, **kwargs):
        if not hasattr(self, "_initialized"):
            self.db_pool = pooling.MySQLConnectionPool(
                pool_name="mysql-connector-pool",
                pool_size=5,
                host="localhost",
                port=3306,
                user="root",
                password="password",
                database="python_learning"
            )
            self._initialized = True

    @staticmethod
    def execute_sql(sql: str, commit: bool):
        print(f"Executing sql: {sql}")
        instance = Database()
        db = None
        result = None
        try:
            db = instance.db_pool.get_connection()

            with db.cursor() as cursor:
                cursor.execute(sql)
                if sql.strip().startswith("SELECT"):
                    result = cursor.fetchall()
                    print(f"result: {result}")
                elif commit:
                    db.commit()
                    result = cursor.rowcount
        except Exception as e:
            print(f"执行sql出现错误,{e=}")
            result = None
            if db and db.is_connected():
                db.rollback()
        finally:
            if db and db.is_connected():
                db.close()
        return result
