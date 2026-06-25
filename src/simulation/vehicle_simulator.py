import random
from datetime import datetime

from src.simulation.vehicle import Vehicle
from src.simulation.route_generator import RouteGenerator


class VehicleSimulator:

    def __init__(self):

        self.route_generator = RouteGenerator()

    def create_vehicle(self):

        source_node, destination_node, route = (
            self.route_generator.generate_route()
        )

        # -------------------------------------------------
        # Initial Speed Distribution
        # 60% Normal
        # 25% Moderate
        # 15% Heavy
        # -------------------------------------------------

        probability = random.random()

        if probability < 0.15:
            speed = random.randint(5, 15)

        elif probability < 0.40:
            speed = random.randint(18, 30)

        else:
            speed = random.randint(35, 60)

        vehicle = Vehicle(
            vehicle_id=f"CAR_{random.randint(1000,9999)}",
            vehicle_type="CAR",
            speed=speed,
            route_id=f"R_{random.randint(1000,9999)}",
            route=route
        )

        return vehicle

    def generate_event(self, vehicle):

        current_node = vehicle.get_current_node()

        node_data = (
            self.route_generator.graph.nodes[current_node]
        )

        # -------------------------------------------------
        # Dynamic Speed
        # Every GPS event simulates changing traffic
        # -------------------------------------------------

        probability = random.random()

        if probability < 0.15:
            vehicle.speed = random.randint(5, 15)

        elif probability < 0.40:
            vehicle.speed = random.randint(18, 30)

        else:
            vehicle.speed = random.randint(35, 60)

        event = {
            "event_id": f"{vehicle.vehicle_id}_{vehicle.current_route_index}",
            "vehicle_id": vehicle.vehicle_id,
            "vehicle_type": vehicle.vehicle_type,
            "latitude": node_data["y"],
            "longitude": node_data["x"],
            "speed": vehicle.speed,
            "route_id": vehicle.route_id,
            "event_timestamp": datetime.utcnow().isoformat()
        }

        return event