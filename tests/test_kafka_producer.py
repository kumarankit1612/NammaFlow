from src.simulation.vehicle_simulator import VehicleSimulator
from src.streaming.kafka_producer import (
    NammaFlowKafkaProducer
)

simulator = VehicleSimulator()

producer = NammaFlowKafkaProducer()

TOTAL_VEHICLES = 100

event_count = 0

for _ in range(TOTAL_VEHICLES):

    vehicle = simulator.create_vehicle()

    while vehicle.current_route_index < len(vehicle.route):

        event = simulator.generate_event(vehicle)

        producer.publish(event)

        vehicle.move_forward()

        event_count += 1

print(f"Published {event_count} events")