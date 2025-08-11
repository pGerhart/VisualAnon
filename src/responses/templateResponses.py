from flask import Response
import json
from .jsonError import JsonErrorSchema


def normalize_resources(res, errors=None):
    json_dict = {'data': res, 'errors': errors}
    return json.dumps(json_dict)


def custom_response(res, status_code):
    """
    Custom Response Function
    """

    return Response(mimetype="application/json",
                    response=normalize_resources(res),
                    status=status_code
                    ), 200


def error_response(error):
    return Response(
        mimetype="application/json",
        response=normalize_resources(error.status,
                                     JsonErrorSchema().dump(error)),
        status=error.status
    ), error.status

