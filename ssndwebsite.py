from flask import Flask, render_template #flasks is a class for website creation

# creating the website 
app = Flask(__name__)

@app.route("/") #creates a url route, for when someone visits the homepage
def home():
    return render_template("index.html") #renders the html file

if __name__ == "__main__":
    app.run(debug=True, port=5001)

