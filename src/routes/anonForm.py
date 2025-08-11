from flask import Blueprint, render_template
from ..models import District, Country
from .routeMethods import create_bucket_list
visual_anon_form = Blueprint('form_routes', __name__, template_folder='../templates/forms')


@visual_anon_form.route('/district/<country_name>')
def postcodes(country_name):
    district_names = District.get_all_names(country_name)
    return render_template('district_names.html', names=district_names)


@visual_anon_form.route('/age/<country_name>')
def ages(country_name):
    country = Country.load_by_name(country_name)
    return render_template('select_with_unit.html',
                           elements=create_bucket_list(country.ages),
                           unit='years')


@visual_anon_form.route('/height/<country_name>')
def heights(country_name):
    country = Country.load_by_name(country_name)
    return render_template('select_with_unit.html',
                           elements=create_bucket_list(country.heights),
                           unit=country.height_unit)


@visual_anon_form.route('/weight/<country_name>')
def weights(country_name):
    country = Country.load_by_name(country_name)
    return render_template('select_with_unit.html',
                           elements=create_bucket_list(country.weights),
                           unit=country.weight_unit)

