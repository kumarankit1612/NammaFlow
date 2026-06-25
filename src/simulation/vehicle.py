from dataclasses import dataclass
from typing import List


@dataclass
class Vehicle:
    """
    Represents a moving vehicle in the NammaFlow simulation.
    """

    vehicle_id: str
    vehicle_type: str
    speed: float

    route_id: str
    route: List[int]

    current_route_index: int = 0

    def get_current_node(self):
        """
        Returns the current node where the vehicle is located.
        """

        return self.route[self.current_route_index]

    def move_forward(self):
        """
        Moves the vehicle to the next node in the route.
        """

        if self.current_route_index < len(self.route) - 1:
            self.current_route_index += 1

    def has_reached_destination(self):
        """
        Checks if the vehicle reached the final node.
        """

        return self.current_route_index == len(self.route) - 1