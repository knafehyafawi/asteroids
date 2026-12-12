from circleshape import *
from constants import *

class Player(CircleShape):

    def __init__(self, x: int, y: int):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0