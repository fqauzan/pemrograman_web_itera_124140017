from pyramid.view import notfound_view_config


@notfound_view_config(renderer='json')
def notfound_view(exc, request):
    request.response.status = 404
    body = getattr(exc, 'json_body', None)
    if isinstance(body, dict) and 'error' in body:
        return body
    return {'error': 'Resource tidak ditemukan'}