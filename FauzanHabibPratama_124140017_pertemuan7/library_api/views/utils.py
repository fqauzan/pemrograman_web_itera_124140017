from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest


def error(exc_class, message, details=None):
    """Membuat HTTP error dengan body JSON."""
    body = {'error': message}
    if details:
        body['details'] = details
    return exc_class(json_body=body)


def load_json(request, schema):
    """Baca body JSON lalu validasi dengan schema Marshmallow."""
    try:
        payload = request.json_body
    except ValueError:
        raise error(HTTPBadRequest, 'Body harus berupa JSON yang valid')
    try:
        return schema.load(payload)
    except ValidationError as exc:
        raise error(HTTPBadRequest, 'Validasi gagal', exc.messages)