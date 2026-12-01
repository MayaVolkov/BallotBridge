from flask import Flask

app = Flask(__name__)
print(__name__)

@app.route("/")
def home():
    return "BallotBridge is running!"

@app.route("/about")
def about():
    return "BallotBridge explains ballot measures in plain language"

if __name__ == "__main__":
    app.run(debug=True)