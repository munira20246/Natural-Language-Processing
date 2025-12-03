from flask import Flask, url_for, redirect

app = Flask(__name__)

@app.route("/home")
def home():
    return "<h2>This is a home page.</h2>"

@app.route("/Failed/<int:score>")
def Failed(score):
    return "The Student is failed."


@app.route("/Success/<int:score>")
def Success(score):
    return "The Student has passed."


@app.route("/result/<int:marks>")
def my_result(marks):
    res = " "
    if marks < 40:
        res = 'Failed'
    else:
        res = 'Success' 

    return redirect(url_for(res, score = marks))    

if __name__ == "__main__":
    app.run(debug=True)