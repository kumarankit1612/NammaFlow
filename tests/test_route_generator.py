from src.simulation.route_generator import RouteGenerator

generator = RouteGenerator()

source_node, destination_node, route = (
    generator.generate_route()
)

print(
    f"Source Node: {source_node}"
)

print(
    f"Destination Node: {destination_node}"
)

print(
    f"Route Length: {len(route)}"
)

print(
    f"First 10 Nodes: {route[:10]}"
)