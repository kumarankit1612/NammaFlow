import folium

from src.simulation.route_generator import RouteGenerator
from src.common.config import PROJECT_ROOT

generator = RouteGenerator()

source_node, destination_node, route = (
    generator.generate_route()
)

graph = generator.graph

# Get source coordinates
source_data = graph.nodes[source_node]

route_map = folium.Map(
    location=[
        source_data["y"],
        source_data["x"]
    ],
    zoom_start=12
)

# Draw route

route_coordinates = []

for node in route:

    node_data = graph.nodes[node]

    route_coordinates.append(
        (
            node_data["y"],
            node_data["x"]
        )
    )

folium.PolyLine(
    route_coordinates,
    color="red",
    weight=5,
    opacity=0.8
).add_to(route_map)

output_file = PROJECT_ROOT / "data" / "gold" / "sample_route.html"

route_map.save(str(output_file))

print(f"Route saved: {output_file}")