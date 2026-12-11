from flask import Flask, render_template
import json

app = Flask(__name__)

#opening the json file and loading the data
with open("data/words.json") as f:
    words = json.load(f) #saved as a variable called words,
    #json parses through the file and converts the json text into python list of dictionaries 
print(words[0]["word"])


@app.route("/")
def home():
    return render_template("index.html", words=words) #passing the variable words to the index.html file

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True, port = 5001) 