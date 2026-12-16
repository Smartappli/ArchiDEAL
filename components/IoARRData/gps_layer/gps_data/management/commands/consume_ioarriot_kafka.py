"""Consume IoARRIoT Kafka `raw.gps` events into the GPS layer."""

from gps_data.ingestion import ingest_ioarriot_gps_event

from ioarrdata_common.kafka import build_ioarriot_kafka_command

Command = build_ioarriot_kafka_command(
    service_key="gps",
    event_label="GPS",
    model_path="gps_data.GPSFix",
    ingest_event=ingest_ioarriot_gps_event,
)
