import profile

from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone
import os

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///teams.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Team(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(82), nullable=False)
    sport = db.Column(db.String(100), nullable=False)
    stadium = db.Column(db.String(100), nullable=False)
    image = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))


with app.app_context():
    db.create_all()

    teams = [
        {"name": "Minnesota Vikings", "sport": "Football",
            "stadium": "U.S. Bank Stadium", "image": "vikings.png"},
        {"name": "Minnesota Wild", "sport": "Hockey",
            "stadium": "Xcel Energy Center", "image": "wild.png"},
        {"name": "Minnesota Twins", "sport": "Baseball",
            "stadium": "Target Field", "image": "twins.png"},
        {"name": "Minnesota Timberwolves", "sport": "Basketball",
            "stadium": "Target Center", "image": "timberwolves.png"}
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

        try:
            new_team = Team(
                name=name,
                sport=sport,
                stadium=stadium,
                image=filename)

            db.session.add(new_team)
            db.session.commit()

        except Exception as e:
            db.session.rollback()
            print(f"Error adding team to database" + str(e))
            return render_template("teams.html", teams=teams, error="Error adding team to database.")

    return render_template("teams.html", teams=teams)


@app.route("/admin/profiles")
def adminprofiles():
    profiles = Team.query.all()
    return render_template("adminprofiles.html", profiles=profiles)


@app.route("/admin/profiles/Easton")
def admin_profile_easton():
    profiles = Team.query.all()
    return render_template("adminprofiles.html", profiles=profiles)
