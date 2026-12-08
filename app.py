from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/teams")
def teamsPage():
    teams_list = [
        {"name": "Minnesota Vikings", "sport": "Football", "stadium": "U.S. Bank Stadium", "image": "vikings.png"},
        {"name": "Minnesota Wild", "sport": "Hockey", "stadium": "Xcel Energy Center", "image": "wild.png"},
        {"name": "Minnesota Twins", "sport": "Baseball", "stadium": "Target Field", "image": "twins.png"},
        {"name": "Minnesota Timberwolves", "sport": "Basketball", "stadium": "Target Center", "image": "timberwolves.png"}
    ]
    return render_template("teams.html", teams=teams_list)

@app.route("/")
def home():
    return render_template('index.html')

@app.route(/teams", methods=["GET", "POST])
def teamsPage():
    if request.method == "POST":
        name = request.form["name"]