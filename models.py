from db import db

class Plant(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    humidity_level = db.Column(db.Integer, nullable=False)
    watering_duration = db.Column(db.Integer, nullable=False)
    enabled = db.Column(db.Boolean, default=False)
