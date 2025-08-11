import json
from . import mongo_conn_string
from .calculate_helpers import dict_add, multi_eval_sum
from .databases import district_coll
import traceback


def beautify_name(names):
    ans = None
    for name in names:
        if ans is None:
            ans = name
        else:
            ans += f', {name}'
    return ans


class District:
    def __init__(self, country, name, male_population, female_population, population):
        self.country = country
        self.name = name
        self.male_population = male_population
        self.female_population = female_population
        self.population = population

    def __str__(self):
        return str(self.__class__) + ": " + str(self.__dict__)

    @classmethod
    def load_by_name(cls, country, names): #TODO: country übergeben, nicht countryname
        out = None
        for name in names:
            try:
                entry = district_coll.find_one({'country': country}, {f'districts.{name}': 1})
                entry = entry['districts'][name]
                if out is None:
                    out = cls(country,
                              beautify_name(names),
                              entry['male_population'],
                              entry['female_population'],
                              entry['population'])
                else:
                    out.male_population = dict_add(out.male_population, entry['male_population'])
                    out.female_population = dict_add(out.female_population, entry['female_population'])
                    out.population += entry['population']
            except Exception as e:
                print(traceback.format_exc())
                print(e)
                continue
        return out

    @staticmethod
    def get_all_names(country: str):
        districts = district_coll.find_one({'country': country}, {'districts': 1})
        try:
            names = districts['districts'].keys()
        except KeyError as e:
            print(e)
            names = []
        return names

    def get_population_set(self, sex):
        if sex == 'male':
            return self.male_population
        elif sex == 'female':
            return self.female_population
        else:
            return dict_add(self.male_population, self.female_population)

    def get_population_set_values(self, sex):
        return self.get_population_set(sex).values()

    def calculate_sex_population(self, sex):
        return sum(self.get_population_set_values(sex))

    def calculate_age_population(self, sex, ages):
        population_set = self.get_population_set(sex)
        return multi_eval_sum(ages, population_set)
