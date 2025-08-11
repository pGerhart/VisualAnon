import traceback


def multi_eval_sum(values, dic):
    '''
    :param values: selected values by AnonForm
    :param dic: dictionary to multiselect
    :return: sum of choosen values of dict
    '''
    output = -1
    for value in values:
        try:
            output += dic[str(value)]
        except KeyError:
            continue
    # important so that an empty run returns -1
    if output != -1:
        output += 1
    return output


def dict_add(dic1, dic2):
    assert dic1.keys() == dic2.keys()
    out = {}
    for key in dic1.keys():
        out[key] = dic1[key] + dic2[key]
    return out


def multi_dict_add(values, super_dic):
    out = {}
    for value in values:
        if out == {}:
            out = super_dic[value]
        else:
            out = dict_add(out, super_dic[value])
    return out


def scalar_multiply_dict(scalar, dic):
    try:
        for key in dic.keys():
            dic[key] = float(dic[key]) * scalar
    except Exception as e:
        print(traceback.format_exc())
        print(e)
    return dic


def calculate_matching_indices(matching_values, data):
    indices = []

    for value in matching_values:
        try:
            index = list(data).index(value)
            indices.append(index)
        except ValueError:
            continue
    return indices
