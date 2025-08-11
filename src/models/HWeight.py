import json
from .databases import height_coll, weight_coll
from .calculate_helpers import multi_dict_add, dict_add, scalar_multiply_dict
import traceback


def load_distributions(coll, country):
    try:
        data = coll.find_one({'country': country})
        assert data is not None
    except Exception as e:
        # German data is default
        print(f'no HWeight data found for country {country}')
        data = coll.find_one({'country': 'Germany'})
    return data


def calculate_distributions(data, ages, sex):
    """
    works for height as well as weight data

    :param data: distributions fetched from the mongodb for this country
    :param ages: selected ages that should be evaluated
    :param sex: selected sex for final distribution
    :return: unisex, female & male distribution as dict, distribution fitting to the selected sex
    """
    male_distribution = None
    female_distribution = None
    unisex_distribution = None
    male_count = 1
    female_count = 1

    for age in ages:  # TODO: simplify with method
        age = str(age)
        try:
            if male_distribution is None:
                male_distribution = data['male'][age]
            else:
                male_distribution = dict_add(male_distribution, data['male'][age])
                male_count += 1
        except Exception as e:
            print(e)
            print(traceback.format_exc())
        try:
            if female_distribution is None:
                female_distribution = data['female'][age]
            else:
                female_distribution = dict_add(female_distribution, data['female'][age])
                female_count += 1
        except Exception as e:
            print(e)
            print(traceback.format_exc())

    if male_distribution is not None:
        male_distribution = scalar_multiply_dict(1. / male_count, male_distribution)
    if female_distribution is not None:
        female_distribution = scalar_multiply_dict(1. / female_count, female_distribution)
    if male_distribution is not None and female_distribution is not None:
        unisex_distribution = scalar_multiply_dict(0.5, dict_add(male_distribution, female_distribution))

    return unisex_distribution, male_distribution, female_distribution, choose_distribution_by_sex(male_distribution,
                                                                                                   female_distribution,
                                                                                                   unisex_distribution,
                                                                                                   sex)


def calculate_populations(data, old_populations, ages, values):
    """
    calculates the new populations based on the distributions and old populations
    :param data: data fetched from the mongo database
    :param old_populations: current populations
    :param ages: selected ages at the form
    :param values: selected values at the form
    :return: male, female population
    """
    (male_population, female_population) = old_populations
    male_population, female_population = zero_non_selected_age_sizes(ages, male_population, female_population)

    for age in ages:
        age = str(age)
        try:
            male_percentage = 0
            female_percentage = 0
            for value in values:
                male_percentage += data['male'][age][value]
                female_percentage += data['female'][age][value]
            male_population[age] = male_population[age] * male_percentage
            female_population[age] = female_population[age] * female_percentage
        except KeyError as e:
            print(e)
            print(traceback.format_exc())

    return male_population, female_population


def calculate_set_size_no_old_populations(max_population_size, distributions, sex, values):
    """
    :param country: country from mongo
    :param distributions: distributions calculated by the method calculate_distributions
    :param sex: sexes selected at the form
    :param values: values selected at the form
    :return: set size as int
    """
    population_size = max_population_size
    (unisex_distribution, male_distribution, female_distribution, distribution) = distributions
    percentage = 0
    distribution = choose_distribution_by_sex(male_distribution, female_distribution, unisex_distribution, sex)
    for value in values:
        percentage += distribution[value]
    return int(population_size * percentage)


# Helper functions
def zero_non_selected_age_sizes(ages, male_population, female_population):
    new_male = {}
    new_female = {}
    # zero ages that are not selected
    for age in male_population.keys():
        age = str(age)
        if age in [str(iage) for iage in ages]:
            new_male[age] = male_population[age]
        else:
            new_male[age] = 0
    for age in female_population.keys():
        age = str(age)
        if age in [str(iage) for iage in ages]:
            new_female[age] = female_population[age]
        else:
            new_female[age] = 0
    return new_male, new_female


def choose_distribution_by_sex(male_distribution, female_distribution, unisex_distribution, sex):
    if sex == 'male':
        return male_distribution
    if sex == 'female':
        return female_distribution
    return unisex_distribution
