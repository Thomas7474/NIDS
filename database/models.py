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

    def to_dict(self):

        return {

            "id": self.id,
            "timestamp": self.timestamp.strftime("%Y-%m-%d %H:%M:%S"),

            "source_ip": self.source_ip,
            "destination_ip": self.destination_ip,

            "protocol": self.protocol,

            "packet_count": self.packet_count,
            "total_bytes": self.total_bytes,

            "prediction": self.prediction,
            "confidence": round(self.confidence * 100, 2)

        }