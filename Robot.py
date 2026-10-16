from pybricks.ev3devices import Motor, ColorSensor
from pybricks.hubs import EV3Brick
from pybricks.parameters import Port, Direction
from pybricks.robotics import DriveBase


class Robot:
    def __init__(self):
        current_angle = 0

        self.hub = EV3Brick()

        # Tune for your robot!
        self.left_driving_motor = Motor(Port.B, positive_direction=Direction.CLOCKWISE)
        self.right_driving_motor = Motor(Port.C, positive_direction=Direction.CLOCKWISE)
        self.left_attachment_motor = Motor(Port.A)
        self.right_attachment_motor = Motor(Port.D)
        self.movement = DriveBase(self.left_driving_motor, self.right_driving_motor, 56, 100)

        self.left_color_sensor = ColorSensor(Port.S1)
        self.right_color_sensor = ColorSensor(Port.S4)
