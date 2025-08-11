from flask import Blueprint, render_template
from ..models import Country
from config import world_population

main = Blueprint('template_routes', __name__, template_folder='../templates/full_pages')


@main.route('/')
def index():
    return render_template('index.html', active_page='index')


@main.route('/visualAnon')
def visual_anon():
    available_country_names = Country.load_available_country_names()
    return render_template('visualAnon.html',
                           active_page='visualAnon',
                           countries=available_country_names,
                           selected_country='')


@main.route('/visualAnon/<country_name>')
def visual_anon_selected_country(country_name):
    available_country_names = Country.load_available_country_names()
    return render_template('visualAnon.html',
                           active_page='visualAnon',
                           countries=available_country_names,
                           selected_country=country_name)


@main.route('/dataset')
def submit():
    available_population = Country.load_available_country_population()
    cover_percentage = '{:.2f}'.format(available_population * 100. / world_population)

    return render_template('dataset.html', active_page='dataset',
                           available_population=available_population,
                           world_population=world_population,
                           cover_percentage=cover_percentage)


@main.route('/about_us')
def about_us():
    return render_template('about_us.html', active_page='about_us')


@main.route('/imprint')
def imprint():
    return render_template('imprint.html', active_page='imprint')


@main.route('/accessibility')
def accessibility():
    return render_template('accessibility.html', active_page='accessibility')


@main.route('/privacy')
def privacy():
    return render_template('privacy.html', active_page='privacy')
