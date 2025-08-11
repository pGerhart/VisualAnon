from src.models import Country
from src.models.databases import country_coll, district_coll

default_ages = [20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70]
default_heights = [100, 150, 155, 160, 165, 170, 175, 180, 185, 190]
default_weights = [30, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120, 125, 130, 135]
default_height_unit = 'cm'
default_weight_unit = 'kg'
default_has_data = True


def create_country(name, population, ages=default_ages, heights=default_heights,
                   height_unit=default_height_unit, weights=default_weights,
                   weight_unit=default_weight_unit, has_data=default_has_data):
    return Country(name, population, ages, heights, height_unit, weights, weight_unit, has_data)


def test_country(country):
    # check data types
    assert isinstance(country, Country)
    assert isinstance(country.name, str)
    assert isinstance(country.population, int)
    assert all(isinstance(age, int) for age in country.ages)
    assert all(isinstance(height, int) for height in country.heights)
    assert isinstance(country.height_unit, str)
    assert all(isinstance(weight, int) for weight in country.weights)
    assert isinstance(country.weight_unit, str)
    assert isinstance(country.has_data, bool)

    # check has_data is the right value
    available_data = district_coll.find_one({'country': country.name, 'population': {'$ne': 0}})
    if country.has_data is True and available_data is None:
        raise Exception(f'There is no district data for {country.name}, but has_data is True')

    print(f'Successfully checked data types of country {country.name}')
    if country_coll.find_one({'name': country.name}) is not None:
        raise Exception(f'Country {country.name} is already in Database')


def safe_insert_country(country):
    test_country(country)
    ret = country_coll.insert_one(country.__dict__)
    if ret.acknowledged:
        print(f'successfully inserted country {country.name}')
    else:
        print(f'error inserting country {country.name}')


if __name__ == '__main__':
    ages = [20, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85]
    new_country = create_country('Japan', 124214766, ages=ages, has_data=False)
    safe_insert_country(new_country)
