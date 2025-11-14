from day_03.Book import Book
from day_03.Database import Database
from day_03.User import User

class BookError(Exception):
    pass

class BookNotFound(BookError):
    pass

class BookAlreadyBorrowed(BookError):
    pass


class LibraryManager:

    def __init__(self):
        pass

    # [TODO: 完成 save 方法]
    def save(self):
        # 序列化 self.books 到 JSON
        pass

    # [TODO: 完成 load 方法]
    def load(self):
        # 从 JSON 文件反序列化到 self.books
        pass

    def add_book(self, book: Book):
        book.save()
        pass

    @staticmethod
    def find_book(book_id: str) -> Book:
        return Book.select_by_id(book_id)

    def borrow_book(self, book_id: str, user_id: str):
        # 1. try: 查找书
        book = LibraryManager.find_book(book_id)
        if book is None:
            raise BookNotFound(f'没有找到这本书:{book_id}')
        if book.is_borrow:
            raise BookAlreadyBorrowed(f'这本书已经被借出去了:{book_id}')
        book.update(is_borrow=True, borrow_id=user_id)
        print(f'借书成功哦,{book.title}被{user_id}接走')

    @staticmethod
    def return_book(book_id: str):
        book = Book.select_by_id(book_id)
        book.update(is_borrow=False, borrow_id=None)
        print(f"图书{book.title}归还成功")


# --- 主程序执行区 ---
if __name__ == '__main__':
    Database.execute_sql('TRUNCATE `book`', commit=True)
    Database.execute_sql('TRUNCATE `user`', commit=True)
    manager = LibraryManager()
    u1 = User('1', '张三')
    u2 = User('2', 'lisa')
    u1.save()
    u2.save()

    # 示例书本
    book1 = Book(id='978-01', title='Python Mastery', author='Gemini')
    book2 = Book(id='978-02', title='EAFP Handbook', author='A. Dev')

    manager.add_book(book1)
    manager.add_book(book2)

    # 尝试借阅
    try:
        manager.borrow_book('978-01', u1.id)
        manager.borrow_book('978-01', u2.id)  # 期望抛出 BookAlreadyBorrowed
    except BookError as e:
        print(f"操作失败: {e}")

    manager.save()
