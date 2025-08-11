from . import Schema, fields, post_load


def create_label(values, unit):
    return


def evaluate_sex(sex):
    if sex == ['male']:
        return 'male'
    elif sex == ['female']:
        return 'female'
    else:
        return ''


class AnonForm:
    def __init__(self, country, districts, sex, ages, heights, weights):
        self.country = country
        self.districts = districts
        self.sex = evaluate_sex(sex)
        self.ages = ages
        self.heights = heights
        self.weights = weights

    def age_label(self):
        return self.ages

    def height_label(self):
        return self.heights

    def weight_label(self):
        return self.weights


class AnonFormSchema(Schema):
    country = fields.Str()
    districts = fields.List(fields.Str())
    sex = fields.List(fields.Str())
    ages = fields.List(fields.Str())
    heights = fields.List(fields.Str())
    weights = fields.List(fields.Str())

    @post_load
    def make_form(self, data, **kwargs):
        return AnonForm(**data)
