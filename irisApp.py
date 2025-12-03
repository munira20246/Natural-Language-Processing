import pickle
from flask import Flask, request

model = pickle.load(open("model.pkl"))

app = Flask(__name__)




if __name__ == "__main__":
    app.run(debug=True)

