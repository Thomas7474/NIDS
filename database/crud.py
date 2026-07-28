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

    return PacketLog.query.order_by(
        PacketLog.timestamp.desc()
    ).all()


def get_recent_predictions(limit=50):

    return PacketLog.query.order_by(
        PacketLog.timestamp.desc()
    ).limit(limit).all()


def get_total_packets():

    return PacketLog.query.count()


def get_attack_packets():

    return PacketLog.query.filter(
        PacketLog.prediction != "BENIGN"
    ).count()


def get_benign_packets():

    return PacketLog.query.filter_by(
        prediction="BENIGN"
    ).count()


def delete_all_predictions():

    PacketLog.query.delete()

    db.session.commit()