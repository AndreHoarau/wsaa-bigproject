# Using Flask to build the rest server
# Author: Andre Hoarau
# Imports for the flask server
from flask import Flask, request, jsonify, abort

app = Flask(__name__)

@app.route('/')
def index():
    return "This is the main page"




if __name__ == "__main__":
    app.run(debug = True)
