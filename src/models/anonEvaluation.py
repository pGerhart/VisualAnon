from .district import District
from .country import Country
from .anonForm import AnonForm
from .Height import Height
from .Weight import Weight
from copy import deepcopy


class AnonEvaluation:
    def __init__(self, anon_form):
        self.anon_form = None
        self.country_set = -1
        self.district_set = -1
        self.sex_set = -1
        self.age_set = -1
        self.height_set = -1
        self.weight_set = -1

        self.anon_form = anon_form

        self.country = Country.load_by_name(anon_form.country)
        self.district = District.load_by_name(anon_form.country, anon_form.districts)
        self.height = Height.load(self.country, self.district, anon_form.sex, anon_form.ages, anon_form.heights)
        self.weight = Weight.load(self.country, self.height , anon_form.sex, anon_form.ages, anon_form.weights)

        if self.country is not None:
            self.country_set = self.country.population

        if self.district is not None:
            self.district_set = self.district.population
            if anon_form.sex != '':  # does not make sense if there are both genders
                self.sex_set = self.district.calculate_sex_population(anon_form.sex)
            self.age_set = self.district.calculate_age_population(anon_form.sex, anon_form.ages)

        if self.height is not None:
            self.height_set = self.height.set_size
        if self.weight is not None:
            self.weight_set = self.weight.set_size

    def anonymity_set(self):
        values = [self.country_set, self.district_set, self.sex_set, self.age_set, self.height_set, self.weight_set]
        for element in values[:]:
            if element == -1:
                values.remove(element)
        return min(values)

