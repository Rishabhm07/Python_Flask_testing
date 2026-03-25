from flask import Flask

app = Flask(__name__)
@app.route('/')
def home():
     return ("hello boss this is home page!")

     app.run(debug=True)

@app.route('/second')
def second():
     
     return ('Hello this is the second page')

if __name__ == '__main__':
     app.run(debug=True)