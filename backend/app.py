from flask import Flask, jsonify, request
from flask_cors import CORS
from pymongo import MongoClient

app = Flask(__name__)
CORS(app)

app.run(host='10.8.0.155', port=5000, debug=True)


@app.route('/api/message')
def message():
    return jsonify({'message': 'Hello from Flask!'})

# Replace with your MongoDB URI (use Atlas or local MongoDB)
client = MongoClient("mongodb://localhost:27017/")  # or your Atlas URI
db = client["alumni_db"]
alumni_collection = db["alumni"]

# Route: Get all alumni
@app.route('/alumni', methods=['GET'])
def get_alumni():
    alumni_list = list(alumni_collection.find({}, {"_id": 0}))  # Remove Mongo _id field
    return jsonify(alumni_list)

# Route: Save a new request (mentorship, etc.)
@app.route('/request', methods=['POST'])
def save_request():
    data = request.json
    db["requests"].insert_one(data)
    return jsonify({"status": "success", "message": "Request saved"})

if __name__ == '__main__':
    app.run(debug=True)
