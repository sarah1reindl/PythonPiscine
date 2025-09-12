from pymongo import MongoClient

def get_mongo_client(host: str, port: int) -> MongoClient:
    client = MongoClient("localhost", 27017)
    return client






from pymongo import MongoClient

def get_mongo_client(host: str, port: int) -> MongoClient:
    return MongoClient(f"mongodb://admin:secret@{host}:{port}/?authSource=admin")
def get_all_laureates(client: MongoClient) -> list[dict]:
    database = client["nobel"]
    laureates = database["laureates"]
    return list(laureates.find())
client = get_mongo_client("localhost", 27017)
laureates = get_all_laureates(client)

print(laureates[-1])







from pymongo import MongoClient
def get_mongo_client(host: str, port: int) -> MongoClient:
    return MongoClient(f"mongodb://admin:secret@{host}:{port}/?authSource=admin")

def get_laureates_information(client: MongoClient) -> list[dict]:
    database = client["nobel"]
    laureates = database["laureates"]
    return list(laureates.find({}, {"firstname": 1, "surname": 1, "born": 1, "_id": 0}))
def get_prize_categories(client: MongoClient) -> list[str]:
    database = client["nobel"]
    prizes = database["prizes"]
    return prizes.nobel("category")

client = get_mongo_client("localhost", 27017)
laureates = get_laureates_information(client)
for i in range(2):
    print(laureates[i])







from pymongo import MongoClient
def get_mongo_client(host: str, port: int) -> MongoClient:
    return MongoClient(f"mongodb://admin:secret@{host}:{port}/?authSource=admin")

def get_category_laureates(client: MongoClient, category: str) -> list[dict] :
    database = client["nobel"]
    prizes = database["prizes"]
    return list(prizes.find({"category": category}, {"surname": 1, "firstname": 1, "category": 1, "_id": 0}))

def get_country_laureates(client: MongoClient, country: str) -> list[dict]:
    database = client["nobel"]
    laureates = database["laureates"]
    return list(laureates.find({"bornCountry": bornCountry}, {"surname": 1, "firstname": 1, "bornCountry": 1, "_id": 0}))

client = get_mongo_client("localhost", 27017)

print("Category = physics:")
category = get_category_laureates(client, "physics")
for i in range(2):
    print(category[i])

    print("\nCountry = France:")
    country = get_country_laureates(client, "France")
    for i in range(2):
        print(country[i])







def get_shared_prizes(client: MongoClient) -> list[dict]:
    database = client["nobel"]
    prizes = database["prizes"]







from pymongo import MongoClient
def get_mongo_client(host: str, port: int) -> MongoClient:
    return MongoClient(f"mongodb://admin:secret@{host}:{port}/?authSource=admin")

def get_laureates_information_sorted(client: MongoClient) -> list[dict]:
    database = client["nobel"]
    laureates = database["laureates"]
    return list(
        laureates.find({}, {"surname": 1, "firstname": 1, "bornCountry": 1, "_id": 0}).sort([("bornCountry", -1), ("born", -1)]))







