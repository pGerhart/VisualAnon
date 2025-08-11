# src/responses/jsonError.py
from marshmallow import fields, Schema

class JsonError():
    """
    standard json Error
    """
    def __init__(self, status, source, title, detail):
        self.status = status
        self.source = source
        self.title = title
        self.detail = detail


class JsonErrorSchema(Schema):
    status = fields.Int()
    source = fields.URL()
    title = fields.String()
    detail = fields.String()

    class Meta:
        ordered = True


def parse_error(source, schema_name):
    return JsonError(400, source, 'unable to parse Data', f'unable to validate given Schema with {schema_name}')


def db_error(source):
    return JsonError(400, source, 'unable to find Data', '')

