from src.simulation.vehicle import Vehicle


vehicle = Vehicle(
    vehicle_id="CAR_001",
    vehicle_type="CAR",
    speed=40,
    route_id="R001",
    route=[100, 101, 102]
)

print(vehicle.get_current_node())

vehicle.move_forward()

print(vehicle.get_current_node())

print(vehicle.has_reached_destination())