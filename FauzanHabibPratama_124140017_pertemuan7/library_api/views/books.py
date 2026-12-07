from pyramid.httpexceptions import HTTPConflict, HTTPNotFound
from pyramid.response import Response
from pyramid.view import view_config

from ..schemas.book import BookSchema, BookUpdateSchema
from ..services.author import AuthorService
from ..services.book import BookService
from .utils import error, load_json


def _get_book_or_404(request):
    book = BookService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if book is None or not book.is_active:
        raise error(HTTPNotFound, 'Buku tidak ditemukan')
    return book


@view_config(route_name='books', request_method='GET', renderer='json')
def list_books(request):
    return BookSchema(many=True).dump(BookService.get_all(request.dbsession))


@view_config(route_name='books', request_method='POST', renderer='json')
def create_book(request):
    data = load_json(request, BookSchema())
    if AuthorService.get_by_id(request.dbsession, data['author_id']) is None:
        raise error(HTTPNotFound, 'Author tidak ditemukan')
    if BookService.get_by_isbn(request.dbsession, data['isbn']):
        raise error(HTTPConflict, 'ISBN sudah terdaftar')
    book = BookService.create(request.dbsession, data)
    request.response.status = 201
    return BookSchema().dump(book)


@view_config(route_name='book_detail', request_method='GET', renderer='json')
def get_book(request):
    return BookSchema().dump(_get_book_or_404(request))


@view_config(route_name='book_detail', request_method='PUT', renderer='json')
def update_book(request):
    book = _get_book_or_404(request)
    data = load_json(request, BookUpdateSchema())
    book = BookService.update(request.dbsession, book, data)
    return BookSchema().dump(book)


@view_config(route_name='book_detail', request_method='DELETE')
def delete_book(request):
    book = _get_book_or_404(request)
    BookService.delete(request.dbsession, book)
    return Response(status=204)