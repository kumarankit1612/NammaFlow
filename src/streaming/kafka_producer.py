import json

from kafka import KafkaProducer

from src.common.config import (
    KAFKA_BOOTSTRAP_SERVERS,
    KAFKA_TOPIC
)


class NammaFlowKafkaProducer:

    def __init__(self):

        self.producer = KafkaProducer(
            bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
            value_serializer=lambda v: json.dumps(v).encode("utf-8")
        )

    def publish(self, event):

        future = self.producer.send(
            KAFKA_TOPIC,
            value=event
        )

        record_metadata = future.get(timeout=10)

        print(
            f"Topic={record_metadata.topic}, "
            f"Partition={record_metadata.partition}, "
            f"Offset={record_metadata.offset}"
        )