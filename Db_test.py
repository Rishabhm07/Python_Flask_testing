from flask import Flask, request, render_template
from datetime import datetime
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

# Home route
@app.route('/')
def home():
    day_of_week = datetime.today().strftime('%A')
    current_time = datetime.now().strftime('%H:%M:%S')

    return render_template(
        'index.html',
        day_of_week=day_of_week,
        current_time=current_time
    )

# Submit route
@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.form)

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

    return data

# Run app
if __name__ == '__main__':
    app.run(debug=True)