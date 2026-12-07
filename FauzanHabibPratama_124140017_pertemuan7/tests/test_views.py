def test_home(testapp):
    res = testapp.get('/', status=200)
    assert res.json['status'] == 'ok'


def test_list_books(testapp):
    res = testapp.get('/books', status=200)
    assert isinstance(res.json, list)