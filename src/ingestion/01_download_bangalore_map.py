import osmnx as ox

print("Downloading Bangalore road network...")

city = "Bangalore, Karnataka, India"

G = ox.graph_from_place(
    city,
    network_type="drive"
)

print("Download completed")
print(G)