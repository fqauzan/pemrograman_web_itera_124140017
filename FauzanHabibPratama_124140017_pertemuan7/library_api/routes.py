def includeme(config):
    config.add_static_view('static', 'static', cache_max_age=3600)

    config.add_route('home', '/')

    config.add_route('authors', '/authors')
    config.add_route('author_detail', '/authors/{id:\\d+}')
    config.add_route('author_books', '/authors/{id:\\d+}/books')

    config.add_route('books', '/books')
    config.add_route('book_detail', '/books/{id:\\d+}')