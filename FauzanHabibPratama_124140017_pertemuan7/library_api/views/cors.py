from pyramid.response import Response
from pyramid.view import view_config


@view_config(route_name='cors')
def cors_preflight(request):
    return Response(status=200)