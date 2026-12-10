from pymongo import MongoClient
uri = "mongodb+srv://hemarajubora1_db_user:Shivajimaharaj2026@cluster0.k5jhsva.mongodb.net/?compressors=zlib"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)