from flask import Flask, request, jsonify
from dotenv import load_dotenv
from pymongo import MongoClient
from typing import TypedDict
import os

app = Flask(__name__)
app.json.sort_keys = False

load_dotenv()

uri = os.getenv("MONGODB_URI")
client = MongoClient(uri)

db = client.get_database(os.getenv("MONGODB_DB_NAME"))
notes = db.get_collection(os.getenv("MONGODB_COLLECTION_NAME"))

class Note(TypedDict):
    message: str
    author: str
    additional_data: dict

@app.route('/user_notes', methods=['GET'])
def get_user_notes():
    try:
        returned_notes = []

        for note in notes.find():
            returned_notes.append(Note(
                message=note["message"],
                author=note["author"],
                additional_data=note["additional_data"]
            ))

    except Exception as e:
        raise Exception("Unable to find document beacuse of", e)
    
    return jsonify(returned_notes), 200

@app.route('/user_notes', methods=['POST'])
def post_user_note():

    req_data = request.get_json()

    try:
        notes.insert_one(Note(
            message=req_data["message"], 
            author=req_data["author"],
            additional_data=req_data["additional_data"]
        ))

    except Exception as e:
        raise Exception("Unable to post document because of", e)

    return jsonify("Inserted")

if __name__ == '__main__':
    app.run(port=6002)