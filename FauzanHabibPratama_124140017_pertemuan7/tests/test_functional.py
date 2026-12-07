def _make_author(testapp, email='tes@example.com'):
    res = testapp.post_json(
        '/authors',
        {'name': 'Penulis Tes', 'email': email, 'bio': 'bio'},
        status=201,
    )
    return res.json['id']


def _book_payload(author_id, isbn='9781234567890'):
    return {
        'title': 'Buku Tes',
        'isbn': isbn,
        'price': 50000,
        'year': 2024,
        'author_id': author_id,
    }


def test_create_and_get_author(testapp):
    author_id = _make_author(testapp)
    res = testapp.get(f'/authors/{author_id}', status=200)
    assert res.json['email'] == 'tes@example.com'


def test_duplicate_author_email(testapp):
    _make_author(testapp, 'dup@example.com')
    res = testapp.post_json(
        '/authors',
        {'name': 'Lain', 'email': 'dup@example.com'},
        status=409,
    )
    assert res.json['error'] == 'Email sudah terdaftar'


def test_create_book(testapp):
    author_id = _make_author(testapp, 'a1@example.com')
    res = testapp.post_json('/books', _book_payload(author_id), status=201)
    assert res.json['title'] == 'Buku Tes'


def test_create_book_validation_error(testapp):
    res = testapp.post_json(
        '/books',
        {'title': 'A', 'isbn': '1', 'price': 0, 'author_id': 1},
        status=400,
    )
    assert res.json['error'] == 'Validasi gagal'


def test_create_book_unknown_author(testapp):
    testapp.post_json('/books', _book_payload(9999), status=404)


def test_duplicate_isbn(testapp):
    author_id = _make_author(testapp, 'a2@example.com')
    testapp.post_json('/books', _book_payload(author_id), status=201)
    testapp.post_json('/books', _book_payload(author_id), status=409)


def test_update_book(testapp):
    author_id = _make_author(testapp, 'a3@example.com')
    book = testapp.post_json(
        '/books', _book_payload(author_id, '9781111111111'), status=201
    ).json
    res = testapp.put_json(f"/books/{book['id']}", {'price': 99000}, status=200)
    assert res.json['price'] == 99000


def test_soft_delete_book(testapp):
    author_id = _make_author(testapp, 'a4@example.com')
    book = testapp.post_json(
        '/books', _book_payload(author_id, '9782222222222'), status=201
    ).json
    testapp.delete(f"/books/{book['id']}", status=204)
    testapp.get(f"/books/{book['id']}", status=404)


def test_author_books(testapp):
    author_id = _make_author(testapp, 'a5@example.com')
    testapp.post_json(
        '/books', _book_payload(author_id, '9783333333333'), status=201
    )
    res = testapp.get(f'/authors/{author_id}/books', status=200)
    assert len(res.json) == 1


def test_delete_author_cascades(testapp):
    author_id = _make_author(testapp, 'a6@example.com')
    testapp.post_json(
        '/books', _book_payload(author_id, '9784444444444'), status=201
    )
    testapp.delete(f'/authors/{author_id}', status=204)
    testapp.get(f'/authors/{author_id}', status=404)