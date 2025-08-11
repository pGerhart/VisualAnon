from src.models import Country
from src.models.databases import district_coll, country_coll
import json


def check_key_mongo(key):
    key = str(key)
    if '.' in key or '$' in key:
        raise Exception(key, 'is not a valid MongoDB key')


def test_district_dict(district_dict, country):
    assert isinstance(country, Country)
    assert isinstance(district_dict, dict)

    # check outer dict
    # check needed Keys
    for key in ['country', 'districts', 'population']:
        if key not in district_dict:
            raise KeyError(f'{key} is not in district_dict')

    # check datatypes for those Keys
    assert isinstance(district_dict['country'], str)
    assert isinstance(district_dict['population'], int)
    assert isinstance(district_dict['districts'], dict)

    # check districts
    for district in district_dict['districts'].keys():
        # check needed keys
        for key in ['female_population', 'male_population', 'population']:
            if key not in district_dict['districts'][district]:
                raise KeyError(f'{key} is not in district {district}')
        # check datatypes for those keys
        assert isinstance(district_dict['districts'][district]['population'], int)
        assert isinstance(district_dict['districts'][district]['male_population'], dict)
        assert isinstance(district_dict['districts'][district]['female_population'], dict)
        # check if all needed ages for the country are in the population dicts
        for age in country.ages:
            check_key_mongo(age)
            if str(age) not in district_dict['districts'][district]['male_population']:
                raise KeyError(f'{age} is not in male_population for district {district}')
            if str(age) not in district_dict['districts'][district]['female_population']:
                raise KeyError(f'{age} is not in female_population for district {district}')
            # check datatypes for the age buckets
            assert isinstance(district_dict['districts'][district]['male_population'][str(age)], int)
            assert isinstance(district_dict['districts'][district]['female_population'][str(age)], int)
    print(f'Successfully checked data structure of district_dict for {country.name}')

    # check if data already in database
    if district_coll.find_one({'country': country.name}) is not None:
        raise Exception(f'District data for country {country.name} is already in Database')

    # check if population is as expected
    if district_coll['population'] == 0:
        raise Exception(f'population for district data of {country.name} is 0')


def safe_insert_district(country_name, district_dict):
    country = Country.load_by_name(country_name)
    test_district_dict(district_dict, country)
    ret = district_coll.insert_one(district_dict)
    if ret.acknowledged:
        print(f'successfully inserted district data for {country_name}')
        ret = country_coll.update_one({'name': country_name}, {'$set': {'has_data': True}}, upsert=False)
        if ret.acknowledged == 1:
            print(f'successfully updated has_data for country {country_name}')
        else:
            print(f'unable to update has_data for country {country_name}')
    else:
        print(f'error inserting district data for {country_name}')


if __name__ == '__main__':
    with open('data/jpn_full_data_01_12_2022.json', 'r') as f:
        district_data = json.load(f)
        safe_insert_district('Japan', district_data)
