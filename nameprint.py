from flask import Flask

app = Flask(__name__)
@app.route('/')
def home():
     return ("hello boss this is home page!")

@app.route('/second/<name>')
def second(name):
     print(name)
     #print(name)
     #length = len(name)

     #if length >= 5:
      # return ('Hello this name is too long')
     #else:
     #    return('Nice name')
     result = 'Hello ' + name + ' how are you'
     return result


if __name__ == '__main__':
     app.run(debug=True)