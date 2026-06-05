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
    level: str
    additional_data: dict

@app.route('/user_notes/all', methods=['GET'])
def get_user_notes():
    try:
        returned_notes = []

        for note in notes.find():
            returned_notes.append(Note(
                message=note["message"],
                author=note["author"],
                additional_data=note["additional_data"]
            ))
            
        if len(returned_notes) > 0:
            return jsonify(returned_notes), 200
        else:
            print("no notes")
            return jsonify("No notes"), 404

    except Exception as e:
        return jsonify({
            "error": f"Unable to find document because of: {str(e)}"
        }), 500
    

@app.route('/user_notes/level', methods=['POST'])
def get_user_notes_from_level():
    try:
        req_data = request.get_json()

        returned_notes = []

        for note in notes.find({"level": req_data["level"]}):
            returned_notes.append(Note(
                message=note["message"],
                author=note["author"],
                additional_data=note["additional_data"]
            ))

        if len(returned_notes) > 0:
            return jsonify(returned_notes), 200
        else:
            print("no notes")
            return jsonify("No notes"), 404

    except Exception as e:
        return jsonify({
            "error": f"Unable to find document because of: {str(e)}"
        }), 500

@app.route('/user_notes', methods=['POST'])
def post_user_note():

    req_data = request.get_json()

    try:
        notes.insert_one(Note(
            message=req_data["message"], 
            author=req_data["author"],
            level=req_data["level"],
            additional_data=req_data["additional_data"]
        ))
        
        return jsonify("Inserted")

    except Exception as e:
        return jsonify({
            "error": f"Unable to post document because of: {str(e)}"
        }), 500
        


if __name__ == '__main__':
    app.run(port=6002)