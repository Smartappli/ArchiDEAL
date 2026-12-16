"""Consume IoARRIoT Kafka `raw.sensor` events into the sensor layer."""

from sensor_data.ingestion import ingest_ioarriot_sensor_event

from ioarrdata_common.kafka import build_ioarriot_kafka_command

Command = build_ioarriot_kafka_command(
    service_key="sensor",
    event_label="sensor",
    model_path="sensor_data.DecodedSensorEvent",
    ingest_event=ingest_ioarriot_sensor_event,
)
