import os
import osmnx as ox

CITY = "Bangalore, Karnataka, India"

OUTPUT_FILE = "data/raw/bangalore_graph.graphml"

print("Downloading Bangalore road network...")

G = ox.graph_from_place(
    CITY,
    network_type="drive"
)

os.makedirs("data/raw", exist_ok=True)

ox.save_graphml(
    G,
    OUTPUT_FILE
)

print(f"Graph saved successfully: {OUTPUT_FILE}")