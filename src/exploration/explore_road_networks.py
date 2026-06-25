import osmnx as ox

city = "Bangalore, Karnataka, India"

print("Downloading Bangalore road network...")

G = ox.graph_from_place(
    city,
    network_type="drive"
)

print("\nGraph Summary")
print(G)

print("\nNumber of Nodes:")
print(len(G.nodes))

print("\nNumber of Edges:")
print(len(G.edges))

first_node = list(G.nodes(data=True))[0]

print("\nSample Node:")
print(first_node)