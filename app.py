from flask import Flask, render_template
import json

app = Flask(__name__)

#opening the words file and loading the data
with open("data/words.json") as f:
    words = json.load(f) #saved as a variable called words,
    #json parses through the file and converts the json text into python list of dictionaries 
print(words[0]["word"])

#opening the measures file and loading the data
with open("data/measures.json") as f:
    measures = json.load(f) #saved as a variable called measures,
    #json parses through the file and converts the json text into python list of dictionaries


@app.route("/")
def home():
    return render_template("index.html", words=words, measures=measures) #passing the variable words to the index.html file

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True, port = 5001) 