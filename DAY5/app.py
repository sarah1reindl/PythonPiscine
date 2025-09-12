#PARTIE2
from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def hello():
    return {"message": "Hello world, this is my first web API!"}








from fastapi import FastAPI
from pymongo import MongoClient
from bson.json_util import dumps
import json

app = FastAPI()
client = MongoClient("mongodb://admin:secret@localhost:27017/?authSource=admin")
Database = client["nobel"]
collection = Database["laureates"]
@app.get("/laureates")
def laureates():
    try:
        cursor = collection.find().sort([
            ("prizes.year", 1),
            ("surname", 1)
        ])
        laureates_json = json.loads(dumps(cursor))
        return laureates_json

    except Exception as e:
        return {"error": str(e)}








from fastapi import FastAPI
from pymongo import MongoClient
from bson.json_util import dumps
import json

app = FastAPI()
client = MongoClient("mongodb://admin:secret@localhost:27017/?authSource=admin")
Database = client["nobel"]
prizes_collection = Database["prizes"]
@app.get("/prizes")
def prizes():
    try:
        cursor = prizes_collection.find().sort([
            ("year", 1),
            ("category", -1)
        ])
        prizes_json = json.loads(dumps(cursor))
        return prizes_json
    except Exception as e:
        return {"error": str(e)}









from fastapi import FastAPI
from pymongo import MongoClient
from bson.json_util import dumps
import json

    app = FastAPI()
    client = MongoClient("mongodb://admin:secret@localhost:27017/?authSource=admin")
    Database = client["nobel"]
    l_collection = Database["laureates"]
    p_collection = Database["prizes"]
    @app.get("/laureates")
    def laureates():
        try:
            cursor = l_collection.find().sort([
                ("prize", 1),
                ("surname", 1)

            ])
            laureates_json = json.loads(dumps(cursor))
            return laureates_json
        except Exception as e:
            return {"error": str(e)}

    @app.get("/prizes")
    def prizes():










#PARTIE3



































