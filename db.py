from pymongo import MongoClient

MONGO_URI = "mongodb+srv://sandheera:Task1234@cluster0.lvpaj.mongodb.net/task_manager?retryWrites=true&w=majority"

client = MongoClient(MONGO_URI)
db = client["task_manager"]
collection = db["submitted_tasks"]
