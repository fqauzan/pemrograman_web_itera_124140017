import transaction
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from ..models import get_database_url, get_session_factory, get_tm_session
from ..models.author import Author
from ..models.book import Book


def main():
    config_uri = 'development.ini'
    setup_logging(config_uri)
    settings = get_appsettings(config_uri)
    settings['sqlalchemy.url'] = get_database_url()

    engine = engine_from_config(settings, 'sqlalchemy.')
    session_factory = get_session_factory(engine)

    with transaction.manager:
        db = get_tm_session(session_factory, transaction.manager)

        author = db.query(Author).filter_by(email='penulis@example.com').first()
        if not author:
            author = Author(
                name='Penulis Contoh',
                email='penulis@example.com',
                bio='Data awal untuk pengujian',
            )
            db.add(author)

        seeds = [
            ('Buku Pertama', '9780000000001', 59000.0, 2020),
            ('Buku Kedua', '9780000000002', 75000.0, 2022),
        ]
        for title, isbn, price, year in seeds:
            if not db.query(Book).filter_by(isbn=isbn).first():
                db.add(Book(title=title, isbn=isbn, price=price, year=year, author=author))


if __name__ == '__main__':
    main()