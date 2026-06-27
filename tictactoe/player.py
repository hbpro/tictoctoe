"""Player abstraction."""
from dataclasses import dataclass


@dataclass
class Player:
    name: str
    mark: str
