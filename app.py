from flask import Flask, render_template, request
import os

app = Flask(__name__)

teams = [
    {"name": "Minnesota Vikings", "sport": "Football", "stadium": "U.S. Bank Stadium", "image": "vikings.png"},
    {"name": "Minnesota Wild", "sport": "Hockey", "stadium": "Xcel Energy Center", "image": "wild.png"},
    {"name": "Minnesota Twins", "sport": "Baseball", "stadium": "Target Field", "image": "twins.png"},
    {"name": "Minnesota Timberwolves", "sport": "Basketball", "stadium": "Target Center", "image": "timberwolves.png"}
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/teams", methods=["GET", "POST"])
def teamsPage():
    if request.method == "POST":
        name = request.form["name"]
        sport = request.form["sport"]
        stadium = request.form["stadium"]
        
        logo = request.files["logo"]
        if logo and logo.filename != "":
            filename = logo.filename
            logo.save(os.path.join("static/images", filename))
        else:
            filename = "default.png"
        
        teams.append({
            "name": name,
            "sport": sport,
            "stadium": stadium,
            "image": filename
        })
    
    return render_template("teams.html", teams=teams)