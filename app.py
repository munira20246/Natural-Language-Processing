from flask import Flask

app = Flask(__name__)

@app.route("/home")
def home():
    return "<h2>Welcome to my home eibar chole jau bye bye</h2>"
if __name__ == "__main__":
    app.run(debug=True)