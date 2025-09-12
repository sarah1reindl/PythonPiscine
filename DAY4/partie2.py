from pymongo import MongoClient

def get_mongo_client(host: str, port: int) -> MongoClient:
    return MongoClient(f"mongodb://admin:secret@{host}:{port}/?authSource=admin")

def create_award_year_index(client: MongoClient):
    database = client["nobel"]
    laureates = database["laureates"]
    index = laureates.create_index([("prizes.year", -1)])
    return index

def get_laureates_year(client: MongoClient, year: int) -> list[dict]:
    database = client["nobel"]
    laureates = database["laureates"]
    find = laureates.find(
        {"prizes.year": str(year)},
        {"firstname": 1, "surname": 1, "prizes": 1, "_id": 0}
    )
    return list(find)

client = get_mongo_client("localhost", 27017)
print(create_award_year_index(client))
results = get_laureates_year(client, 2004)
for r in results[:3]:
    print(r)







from pymongo import MongoClient

def get_mongo_client(host: str, port: int) -> MongoClient:
    return MongoClient(f"mongodb://admin:secret@{host}:{port}/?authSource=admin")

def create_country_index(client: MongoClient):
    database = client["nobel"]
    laureates = database["laureates"]








