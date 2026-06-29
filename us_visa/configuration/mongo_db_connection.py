import pymongo
import certifi
from urllib.parse import quote_plus


class MongoDBClient:

    def __init__(self, database_name):

        username = "palsayani2005_db_user"
        password = "j5@0h3$t%s!i6V%f(f$c7&Q2"

        username = quote_plus(username)
        password = quote_plus(password)

        mongo_uri = (
            f"mongodb+srv://{username}:{password}"
            "@cluster0.dqfc8lm.mongodb.net/"
            "?appName=Cluster0"
        )

        self.client = pymongo.MongoClient(
            mongo_uri,
            tlsCAFile=certifi.where()
        )

        self.database = self.client[database_name]

        print("MongoDB connection successful")