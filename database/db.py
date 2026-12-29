class Database:
    def __init__(self):
        self.books = {}
        self.users = {}

    def clear(self):
        self.books.clear()
        self.users.clear()

