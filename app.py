import profile

from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone
import os

app = Flask(__name__)
app.secret_key = 'top-secret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///teams.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Team(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    sport = db.Column(db.String(100), nullable=False)
    stadium = db.Column(db.String(100), nullable=False)
    image = db.Column(db.String(100), nullable=False)
    comments = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))

with app.app_context():
    db.create_all()

# Hardcoded starter teams
starter_teams = [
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
        name = request.form.get("name", "").strip()
        sport = request.form.get("sport", "").strip()
        stadium = request.form.get("stadium", "").strip()
        comments = request.form.get("comments", "").strip()
        
        logo = request.files.get("logo")
        if logo and logo.filename != "":
            filename = logo.filename
            logo.save(os.path.join("static/images", filename))
        else:
            filename = "default.png"
        
        new_team = Team(
            name=name,
            sport=sport,
            stadium=stadium,
            image=filename,
            comments=comments
        )
        db.session.add(new_team)
        db.session.commit()
    
    db_teams = Team.query.all()
    all_teams = starter_teams + [
        {"name": t.name, "sport": t.sport, "stadium": t.stadium, "image": t.image}
        for t in db_teams
    ]
    return render_template("teams.html", teams=all_teams)

# Admin routes (adapted from FormsDemo)
@app.route('/admin/teams')
def admin_teams():
    teams = Team.query.all()
    return render_template('admin_teams.html', teams=teams)

@app.route('/admin/teams/append_comments')
def admin_teams_append_comments():
    try:
        teams_to_update = Team.query.all()
        for team in teams_to_update:
            if team.comments is None:
                team.comments = ""
            if "verified" not in team.comments.lower():
                team.comments += " - verified"
        db.session.commit()
        return redirect(url_for('admin_teams'))
    except Exception as e:
        db.session.rollback()
        return redirect(url_for('admin_teams'))

@app.route('/admin/teams/deletebutton', methods=['POST'])
def admin_teams_delete_button():
    team_id = request.form.get('teamId')
    team = Team.query.get(team_id)
    if team:
        db.session.delete(team)
        db.session.commit()
    return redirect(url_for('admin_teams'))

@app.route('/admin/teams/edit', methods=['GET', 'POST'])
def admin_teams_edit():
    if request.method == 'POST':
        team_id = request.form.get('teamId', type=int)
        team = Team.query.get(team_id)
        if team:
            team.name = request.form.get('name')
            team.sport = request.form.get('sport')
            team.stadium = request.form.get('stadium')
            team.comments = request.form.get('comments')
            db.session.commit()
        return redirect(url_for('admin_teams'))
    
    team_id = request.args.get('teamId', type=int)
    team = Team.query.get_or_404(team_id)
    return render_template('teamEdit.html', team=team)