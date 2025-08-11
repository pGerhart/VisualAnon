from flask import Blueprint, request
from ..responses import parse_error, custom_response, error_response, db_error
from ..models import (AnonFormSchema, AnonForm, District, Country, Height, Weight,
                      ChartDataSchema, ChartDataset, ChartData, AnonEvaluation)
from config import contrast_colors
from .routeMethods import parse_data
visual_anon_charts = Blueprint('chart_routes', __name__)


def create_two_data_dataset(label, val1, val2):
    dataset = ChartDataset(label,
                           [val1, val2 - val1],
                           contrast_colors,
                           border_colors=["#fff"],
                           border_width=2)
    return dataset


def create_min_bigger_dataset(label, val, all_values):
    min_bigger_val = min((i for i in all_values if i > val), default=-1)
    if val == -1 or min_bigger_val == -1:
        return None
    return create_two_data_dataset(label, val, min_bigger_val)


@visual_anon_charts.route('/full', methods=['POST'])
def full_chart():
    anon_form = parse_data(request, AnonFormSchema())
    if not isinstance(anon_form, AnonForm):
        error = parse_error('chart_routes', 'AnonFormSchema')
        print(error)
        return error_response(error)

    labels = ['Your Dataset', 'Not matching']
    datasets = []
    anon_eval = AnonEvaluation(anon_form)
    all_values = [anon_eval.country_set, anon_eval.district_set,
                  anon_eval.sex_set, anon_eval.age_set, anon_eval.height_set, anon_eval.weight_set]

    if anon_eval.district_set == -1:
        anon_eval.district_set = 0
    if anon_eval.country_set != -1:
        datasets.append(create_two_data_dataset('District',
                                                anon_eval.district_set,
                                                anon_eval.country_set))
    ds = create_min_bigger_dataset('Sex', anon_eval.sex_set, all_values)
    if ds is not None:
        datasets.append(ds)
    ds = create_min_bigger_dataset('Age', anon_eval.age_set, all_values)
    if ds is not None:
        datasets.append(ds)
    ds = create_min_bigger_dataset('Height', anon_eval.height_set, all_values)
    if ds is not None:
        datasets.append(ds)
    ds = create_min_bigger_dataset('Weight', anon_eval.weight_set, all_values)
    if ds is not None:
        datasets.append(ds)

    chart_data = ChartData(labels, datasets)
    ser_data = ChartDataSchema().dump(chart_data)
    return custom_response(ser_data, 200)


@visual_anon_charts.route('/district', methods=['POST'])
def district_chart():
    anon_form = parse_data(request, AnonFormSchema())
    if not isinstance(anon_form, AnonForm):
        error = parse_error('chart_routes', 'AnonFormSchema')
        print(error)
        return error_response(error)

    district = District.load_by_name(anon_form.country, anon_form.districts)
    if district is None:
        return error_response(db_error('chart_routes'))
    distribution = district.get_population_set(anon_form.sex)

    # remove unnecessary data
    ages = Country.load_by_name(anon_form.country).ages
    for key in list(distribution.keys()):
        if int(key) not in ages:
            distribution.pop(key)

    labels = distribution.keys()
    data = distribution.values()
    dataset = ChartDataset(f'{anon_form.sex} population',
                           data,
                           matching_values=anon_form.ages,
                           labels=labels)
    datasets = [dataset]

    chart_data = ChartData(labels, datasets)
    ser_data = ChartDataSchema().dump(chart_data)
    return custom_response(ser_data, 200)


def h_weight_chart(h_weight, country):
    if isinstance(h_weight, Height):
        unit = country.height_unit
        label_values = country.heights
        label = 'height'
    elif isinstance(h_weight, Weight):
        unit = country.weight_unit
        label_values = country.weights
        label = 'weight'
    else:
        return None, None

    distribution = h_weight.distribution
    if distribution is None:
        return None, None
    for key in list(distribution.keys()):
        if int(key) not in label_values:
            distribution.pop(key)

    labels = [f'{val} {unit}' for val in distribution.keys()]

    ds = ChartDataset(label,
                      distribution.values(),
                      matching_values=h_weight.values,
                      labels=distribution.keys())
    return labels, ds


@visual_anon_charts.route('/height', methods=['POST'])
def heights_chart():
    anon_form = parse_data(request, AnonFormSchema())
    if not isinstance(anon_form, AnonForm):
        error = parse_error('chart_routes', 'AnonFormSchema')
        print(error)
        return error_response(error)

    anon_eval = AnonEvaluation(anon_form)

    if anon_eval.height is None or anon_eval.country is None:
        return error_response(db_error('height_chart'))

    labels, dataset = h_weight_chart(anon_eval.height, anon_eval.country)
    if labels is None or dataset is None:
        return error_response(db_error('height_chart'))

    chart_data = ChartData(labels, [dataset])
    ser_data = ChartDataSchema().dump(chart_data)
    return custom_response(ser_data, 200)


@visual_anon_charts.route('/weight', methods=['POST'])
def weights_chart():
    anon_form = parse_data(request, AnonFormSchema())
    if not isinstance(anon_form, AnonForm):
        error = parse_error('chart_routes', 'AnonFormSchema')
        print(error)
        return error_response(error)
    anon_eval = AnonEvaluation(anon_form)

    country = anon_eval.country
    weight = anon_eval.weight
    if weight is None or country is None:
        return error_response(db_error('weight_chart'))

    labels, dataset = h_weight_chart(weight, country)
    if labels is None or dataset is None:
        return error_response(db_error('weight_chart'))

    chart_data = ChartData(labels, [dataset])
    ser_data = ChartDataSchema().dump(chart_data)
    return custom_response(ser_data, 200)
