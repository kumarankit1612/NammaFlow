from src.simulation.vehicle_simulator import VehicleSimulator

simulator = VehicleSimulator()

vehicle = simulator.create_vehicle()

print(
    f"Route Length = {len(vehicle.route)}"
)

for _ in range(5):

    event = simulator.generate_event(
        vehicle
    )

    print(event)

    vehicle.move_forward()