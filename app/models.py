from . import db
from datetime import datetime

class Incident(db.Model):
    __tablename__ = "incidents"
    __table_args__ = {"schema": "devops_app"}

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    status = db.Column(db.String(50), default="OPEN")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)

    def resolve(self):
        self.status = "RESOLVED"
        self.updated_at = datetime.utcnow()
