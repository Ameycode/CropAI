import pymongo
from pymongo.errors import ConnectionFailure

# Database configuration
MONGO_URI = 'mongodb://localhost:27017/cropai'
DB_NAME = 'cropai'

def get_connection():
    """
    Establish a connection to the MongoDB database and return the database object.
    """
    try:
        client = pymongo.MongoClient(MONGO_URI)
        # The ping command is cheap and does not require auth.
        client.admin.command('ping')
        print("✅ Connected to MongoDB database")
        return client[DB_NAME], client
    except ConnectionFailure as e:
        print(f"❌ Error connecting to MongoDB: {e}")
        return None, None

def close_connection(client):
    """
    Close the given database connection.
    """
    try:
        if client:
            client.close()
            print("🔒 Database connection closed")
    except Exception as e:
        print(f"❌ Error closing connection: {e}")

def get_collection(db, collection_name):
    """
    Returns a collection from the given database.
    """
    if db is not None:
        return db[collection_name]
    else:
        print("❌ Database object is None.")
        return None

# Example usage
if __name__ == "__main__":
    db, client = get_connection()
    if db is not None:
        collections = db.list_collection_names()
        print(f"Collections in {DB_NAME}:", collections)
        close_connection(client)
