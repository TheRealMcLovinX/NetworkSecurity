from pymongo import MongoClient
uri = "mongodb+srv://rushhanisk_db_user:rushda11@cluster0.rohlbvf.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()
except Exception as e:
    raise Exception(
        "The following error occurred: ", e)