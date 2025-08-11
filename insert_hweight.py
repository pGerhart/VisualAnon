from src.models import Country, Height, Weight
from src.models.databases import country_coll, district_coll, height_coll, weight_coll
import json




if __name__ == '__main__':
    country = 'Japan'
    with open('data/hweight/jp_weight.json', 'r') as hght:
        height = json.load(hght)
        height['country'] = country
        print(height)
        weight_coll.insert_one(height)


