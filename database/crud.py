from datetime import datetime

from . import db
from .models import PacketLog


def save_prediction(
    source_ip,
    destination_ip,
    protocol,
    packet_count,
    total_bytes,
    prediction,
    confidence
):
    """
    Save a prediction to the database.
    """

    log = PacketLog(
        timestamp=datetime.now(),
        source_ip=source_ip,
        destination_ip=destination_ip,
        protocol=protocol,
        packet_count=packet_count,
        total_bytes=total_bytes,
        prediction=prediction,
        confidence=confidence
    )

    db.session.add(log)
    db.session.commit()


def get_all_predictions():
    """
    Return all predictions.
    """

    return PacketLog.query.order_by(
        PacketLog.timestamp.desc()
    ).all()


def delete_all_predictions():
    """
    Delete every stored prediction.
    """

    PacketLog.query.delete()
    db.session.commit()