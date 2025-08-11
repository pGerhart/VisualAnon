from flask import Blueprint, render_template
from ..models import Country
from ..responses import custom_response

api = Blueprint('api_routes', __name__)


@api.route('/countries/available')
def available_countries():
    available_country_names = Country.load_available_country_names()
    return custom_response(available_country_names, 200)