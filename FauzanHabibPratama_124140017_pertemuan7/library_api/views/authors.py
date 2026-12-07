from pyramid.httpexceptions import HTTPConflict, HTTPNotFound
from pyramid.response import Response
from pyramid.view import view_config

from ..schemas.author import AuthorSchema, AuthorUpdateSchema
from ..schemas.book import BookSchema
from ..services.author import AuthorService
from ..services.book import BookService
from .utils import error, load_json


def _get_author_or_404(request):
    author = AuthorService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if author is None:
        raise error(HTTPNotFound, 'Author tidak ditemukan')
    return author


@view_config(route_name='authors', request_method='GET', renderer='json')
def list_authors(request):
    authors = AuthorService.get_all(request.dbsession)
    return AuthorSchema(many=True).dump(authors)


@view_config(route_name='authors', request_method='POST', renderer='json')
def create_author(request):
    data = load_json(request, AuthorSchema())
    if AuthorService.get_by_email(request.dbsession, data['email']):
        raise error(HTTPConflict, 'Email sudah terdaftar')
    author = AuthorService.create(request.dbsession, data)
    request.response.status = 201
    return AuthorSchema().dump(author)


@view_config(route_name='author_detail', request_method='GET', renderer='json')
def get_author(request):
    return AuthorSchema().dump(_get_author_or_404(request))


@view_config(route_name='author_detail', request_method='PUT', renderer='json')
def update_author(request):
    author = _get_author_or_404(request)
    data = load_json(request, AuthorUpdateSchema())
    author = AuthorService.update(request.dbsession, author, data)
    return AuthorSchema().dump(author)


@view_config(route_name='author_detail', request_method='DELETE')
def delete_author(request):
    author = _get_author_or_404(request)
    AuthorService.delete(request.dbsession, author)
    return Response(status=204)


@view_config(route_name='author_books', request_method='GET', renderer='json')
def list_author_books(request):
    author = _get_author_or_404(request)
    books = BookService.get_by_author(request.dbsession, author.id)
    return BookSchema(many=True).dump(books)