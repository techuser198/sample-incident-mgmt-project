from flask import Blueprint, render_template, request, redirect, url_for, flash
from .models import Incident
from . import db
from datetime import datetime

main = Blueprint("main", __name__)

@main.route("/")
def index():
    incidents = Incident.query.order_by(Incident.id.desc()).all()
    return render_template("index.html", incidents=incidents)

@main.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        try:
            incident = Incident(
                title=request.form["title"],
                description=request.form["description"]
            )
            db.session.add(incident)
            db.session.commit()
            flash("Incident created successfully", "success")
            return redirect(url_for("main.index"))
        except:
            db.session.rollback()
            flash("Error creating incident", "danger")
    return render_template("create.html")

@main.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    incident = Incident.query.get_or_404(id)
    if request.method == "POST":
        try:
            incident.title = request.form["title"]
            incident.description = request.form["description"]
            incident.updated_at = datetime.utcnow()
            db.session.commit()
            flash("Incident updated successfully", "success")
            return redirect(url_for("main.index"))
        except:
            db.session.rollback()
            flash("Error updating incident", "danger")
    return render_template("edit.html", incident=incident)

@main.route("/resolve/<int:id>")
def resolve(id):
    incident = Incident.query.get_or_404(id)
    incident.resolve()
    db.session.commit()
    flash("Incident resolved", "success")
    return redirect(url_for("main.index"))

@main.route("/delete/<int:id>")
def delete(id):
    incident = Incident.query.get_or_404(id)
    db.session.delete(incident)
    db.session.commit()
    flash("Incident deleted", "warning")
    return redirect(url_for("main.index"))
