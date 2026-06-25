import random

import networkx as nx
import osmnx as ox

from src.common.config import ROAD_NETWORK_PATH


class RouteGenerator:

    def __init__(self):

        print("Loading Bangalore road network...")

        print(f"Graph Path: {ROAD_NETWORK_PATH}")

        self.graph = ox.load_graphml(
            str(ROAD_NETWORK_PATH)
        )

        self.nodes = list(self.graph.nodes)

        print(
            f"Graph Loaded | Nodes={len(self.nodes)}"
        )

    def generate_route(self):
        """
        Generate a random valid route.
        """

        while True:

            source_node = random.choice(
                self.nodes
            )

            destination_node = random.choice(
                self.nodes
            )

            if source_node == destination_node:
                continue

            try:

                route = nx.shortest_path(
                    self.graph,
                    source=source_node,
                    target=destination_node,
                    weight="length"
                )

                return (
                    source_node,
                    destination_node,
                    route
                )

            except Exception:
                continue