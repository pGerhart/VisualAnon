from marshmallow import ValidationError


def parse_data(request, schema):
    try:
        req_data = request.get_json()
        data = schema.load(req_data)
    except ValidationError as err:
        print(err.messages)
        return None
    else:
        return data


def create_bucket_list(input_list):
    answer = []
    for index, elem in enumerate(input_list):
        if index +1 < len(input_list):
            answer.append({'key': elem, 'value': f'{elem} - {int(input_list[index+1])-1}'})
        else:
            answer.append({'key': elem, 'value': f'{elem}+'})
    return answer