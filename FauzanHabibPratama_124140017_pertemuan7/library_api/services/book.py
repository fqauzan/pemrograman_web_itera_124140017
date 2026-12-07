from ..models.book import Book


class BookService:
    @staticmethod
    def get_all(db):
        return db.query(Book).filter(Book.is_active.is_(True)).order_by(Book.id).all()

    @staticmethod
    def get_by_author(db, author_id):
        return (
            db.query(Book)
            .filter(Book.author_id == author_id, Book.is_active.is_(True))
            .order_by(Book.id)
            .all()
        )

    @staticmethod
    def get_by_id(db, book_id):
        return db.get(Book, book_id)

    @staticmethod
    def get_by_isbn(db, isbn):
        return db.query(Book).filter(Book.isbn == isbn).first()

    @staticmethod
    def create(db, data):
        book = Book(**data)
        db.add(book)
        db.flush()
        return book

    @staticmethod
    def update(db, book, data):
        for field, value in data.items():
            setattr(book, field, value)
        db.flush()
        return book

    @staticmethod
    def delete(db, book):
        book.is_active = False  # soft delete
        db.flush()