from pymongo import MongoClient
from . import mongo_conn_string

client = MongoClient(mongo_conn_string)
visual_anon_db = client["VisualAnon"]

district_coll = visual_anon_db["Districts"]
country_coll = visual_anon_db["Countries"]
height_coll = visual_anon_db["Heights"]
weight_coll = visual_anon_db["Weights"]
