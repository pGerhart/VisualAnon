from .databases import country_coll
from . import fields, Schema, post_load
import json


class Country:
    def __init__(self, name: str, population: int, ages, heights, height_unit, weights,
                 weight_unit, has_data: bool = False):
        self.name = name
        self.population = population
        self.ages = ages
        self.heights = heights
        self.height_unit = height_unit
        self.weights = weights
        self.weight_unit = weight_unit
        self.has_data = has_data

    def __str__(self):
        return f'{self.name}, {self.population}, {self.has_data}'

    @classmethod
    def load_by_name(cls, name):
        entry = country_coll.find_one({'name': name})
        if entry is None:
            return None
        return cls(entry['name'],
                   entry['population'],
                   entry['ages'],
                   entry['heights'],
                   entry['height_unit'],
                   entry['weights'],
                   entry['weight_unit'],
                   entry['has_data'])

    @staticmethod
    def load_available_country_names():
        answer = []
        for entry in country_coll.find({'has_data': True}, {'name': 1, '_id': 0}).sort('name', 1):
            answer.append(entry['name'])
        return answer

    @staticmethod
    def load_available_country_population():
        population = 0
        for entry in country_coll.find({'has_data': True}, {'population': 1, '_id': 0}):
            population += entry['population']
        return population
