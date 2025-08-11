from flask import Blueprint, render_template, request
from ..models import AnonFormSchema
from ..responses import parse_error, error_response
from .routeMethods import parse_data
from ..models import AnonEvaluation
visual_anon_eval = Blueprint('eval_routes', __name__, template_folder='../templates/eval')


@visual_anon_eval.route('/check', methods=['POST'])
def anon_evaluation():
    anon_form = parse_data(request, AnonFormSchema())
    if anon_form is None:
        error = parse_error('eval_routes', 'AnonFormSchema')
        print(error)
        return error_response(error)

    anon_eval = AnonEvaluation(anon_form)
    if anon_eval.country is not None:
        status_code = 200
    else:
        status_code = 400
    return render_template('anon_eval.html', anon_eval=anon_eval), status_code

