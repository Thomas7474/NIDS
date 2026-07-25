from . import db


class PacketLog(db.Model):

    __tablename__ = "packet_logs"

    id = db.Column(db.Integer, primary_key=True)

    timestamp = db.Column(
        db.DateTime,
        nullable=False
    )

    source_ip = db.Column(
        db.String(50),
        nullable=False
    )

    destination_ip = db.Column(
        db.String(50),
        nullable=False
    )

    protocol = db.Column(
        db.String(20),
        nullable=False
    )

    packet_count = db.Column(
        db.Integer,
        nullable=False
    )

    total_bytes = db.Column(
        db.Integer,
        nullable=False
    )

    prediction = db.Column(
        db.String(50),
        nullable=False
    )

    confidence = db.Column(
        db.Float,
        nullable=False
    )