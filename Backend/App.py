from flask import Flask, jsonify, request
from dotenv import load_dotenv
import os
import pymongo

# Load environment variables
load_dotenv()
  
# Get MongoDB URI
MONGO_URL = os.getenv('MONGO_URL')

# Connect to MongoDB
client = pymongo.MongoClient(MONGO_URL)

# Create database
db = client.test

# Create collection
collection = db['flask-tutorial']

# Create Flask app
app = Flask(__name__)

# Submit route
@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.json)

    collection.insert_one(form_data)

    return "Form submitted successfully"

@app.route('/view')
def view():

    data = collection.find()
    data = list(data)

    for item in data:
        print(item)
        del item['_id']
        

    data = {
        'data': data
    }

    return jsonify(data)

# Run app
if __name__ == '__main__':
 app.run(host='localhost', port=9000, debug=True)
