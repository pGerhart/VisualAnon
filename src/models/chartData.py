import random
from marshmallow import Schema, fields
from .calculate_helpers import calculate_matching_indices
from config import matching_color_rgb, not_matching_color_rgb


def create_random_color():
    rand_color = random.randint(100, 200)
    return rand_color


class ChartData:
    def __init__(self, labels, datasets):
        self.labels = labels
        self.datasets = datasets


class ChartDataset:
    def __init__(self, label, data, background_colors=None, border_colors=None, matching_values=[], border_width=1,
                 labels=[]):
        self.label = label
        self.data = data
        self.borderWidth = border_width
        if background_colors is not None and border_colors is not None:
            self.backgroundColor = background_colors
            self.borderColor = border_colors
        # random assignment
        else:
            self.backgroundColor = []
            self.borderColor = []
            for i in range(len(data)):
                v = create_random_color()
                self.backgroundColor.append(f'rgba({v},{v},{v},0.6)')
                self.borderColor.append(f'rgba({v},{v},{v},1)')

        for index in calculate_matching_indices(matching_values, labels):
            if -1 < index < len(data):
                (r, g, b) = matching_color_rgb
                self.backgroundColor[index] = f'rgba({r},{g},{b},0.6)'
                self.borderColor[index] = f'rgba({r},{g},{b},1)'


class ChartDatasetSchema(Schema):
    label = fields.Str()
    data = fields.List(fields.Float())
    backgroundColor = fields.List(fields.Str())
    borderColor = fields.List(fields.Str())
    borderWidth = fields.Int()

    class Meta:
        ordered = True


class ChartDataSchema(Schema):
    labels = fields.List(fields.Str())
    datasets = fields.List(fields.Nested(ChartDatasetSchema))

    class Meta:
        ordered = True
