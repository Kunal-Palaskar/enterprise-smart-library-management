class LibraryService:
    def __init__(self):
        self.books = {}
        self.users = {}

    def add_book(self, book):
        self.books[book.book_id] = book
        return book

    def add_user(self, user):
        self.users[user.user_id] = user
        return user

    def get_book(self, book_id):
        return self.books.get(book_id)

    def get_user(self, user_id):
        return self.users.get(user_id)

    def get_all_books(self):
        return list(self.books.values())

    def get_all_users(self):
        return list(self.users.values())

    def borrow_book(self, user_id, book_id):
        user = self.get_user(user_id)
        book = self.get_book(book_id)

        if user is None or book is None:
            return False

        if book.available <= 0:
            return False

        if book_id in user.borrowed_books:
            return False

        book.available -= 1
        user.borrowed_books.append(book_id)

        return True

    def return_book(self, user_id, book_id):
        user = self.get_user(user_id)
        book = self.get_book(book_id)

        if user is None or book is None:
            return False

        if book_id not in user.borrowed_books:
            return False

        book.available += 1
        user.borrowed_books.remove(book_id)

        return True
