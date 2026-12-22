
from flask import Flask

app = Flask(__name__)

@app.route('/Welcome')
def welcome():
    return "<center><big>Os_Flaskapp</big></center><hr>"

if __name__ == '__main__':
    app.run(debug=True)
