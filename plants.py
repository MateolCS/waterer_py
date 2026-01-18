from flask import Blueprint, render_template, request, redirect, session
from models import Plant
from db import db

plants_bp = Blueprint("plants", __name__)

def login_required():
    return "user" in session


@plants_bp.route("/dashboard")
def dashboard():
    if not login_required():
        return redirect("/login")

    plants = Plant.query.all()
    return render_template("dashboard.html", plants=plants)


@plants_bp.route("/plants/create", methods=["POST"])
def create_plant():
    if not login_required():
        return redirect("/login")

    plant = Plant(
        name=request.form["name"],
        humidity_level=int(request.form["humidity"]),
        watering_duration=int(request.form["duration"]),
    )

    db.session.add(plant)
    db.session.commit()
    return redirect("/dashboard")


@plants_bp.route("/plants/<int:id>/activate")
def activate_plant(id):
    if not login_required():
        return redirect("/login")

    Plant.query.update({Plant.enabled: False})
    plant = Plant.query.get(id)
    plant.enabled = True
    db.session.commit()

    return redirect("/dashboard")


@plants_bp.route("/plants/<int:id>/delete")
def delete_plant(id):
    if not login_required():
        return redirect("/login")

    plant = Plant.query.get(id)
    db.session.delete(plant)
    db.session.commit()

    return redirect("/dashboard")
