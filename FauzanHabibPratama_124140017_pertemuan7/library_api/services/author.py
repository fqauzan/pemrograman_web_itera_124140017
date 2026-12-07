from ..models.author import Author


class AuthorService:
    @staticmethod
    def get_all(db):
        return db.query(Author).order_by(Author.id).all()

    @staticmethod
    def get_by_id(db, author_id):
        return db.get(Author, author_id)

    @staticmethod
    def get_by_email(db, email):
        return db.query(Author).filter(Author.email == email).first()

    @staticmethod
    def create(db, data):
        author = Author(**data)
        db.add(author)
        db.flush()
        return author

    @staticmethod
    def update(db, author, data):
        for field, value in data.items():
            setattr(author, field, value)
        db.flush()
        return author

    @staticmethod
    def delete(db, author):
        db.delete(author)  # buku milik author ikut terhapus (cascade)
        db.flush()