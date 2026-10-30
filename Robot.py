import math
from pybricks.ev3devices import Motor, ColorSensor
from pybricks.hubs import EV3Brick
from pybricks.parameters import Port, Direction
from pybricks.robotics import DriveBase
from pybricks.tools import wait


class Robot:
    def __init__(self):
        self.hub = EV3Brick()

        # Tune for your robot!
        self.left_driving_motor = Motor(Port.B, positive_direction=Direction.CLOCKWISE)
        self.right_driving_motor = Motor(Port.C, positive_direction=Direction.CLOCKWISE)
        self.left_attachment_motor = Motor(Port.A)
        self.right_attachment_motor = Motor(Port.D)
        self.wheel_diameter = 56
        self.axle_track = 120
        self.movement = DriveBase(self.left_driving_motor, self.right_driving_motor, self.wheel_diameter, self.axle_track)
        self.movement.settings(straight_acceleration=1000, turn_acceleration=500)

        self.left_color_sensor = ColorSensor(Port.S1)
        self.right_color_sensor = ColorSensor(Port.S4)

    # Starts driving at given speed and turn_rate (deg/s)
    def go(self, speed, turn_rate=0):
        self.movement.drive(speed, turn_rate)

    # Holds both motors, should be used most often to stop
    def brake(self):
        self.left_driving_motor.hold()
        self.right_driving_motor.hold()

    # Drives for given speed and millimetres (mm)
    def drive_for_mm(self, speed, accel, distance, skip=False):
        default_speed, default_accel, _, _ = self.movement.settings()
        self.movement.settings(straight_speed=speed, straight_acceleration=accel)
        self.movement.straight(distance, wait=skip)
        self.movement.settings(straight_speed=default_speed, straight_acceleration=default_accel)

    # Drives for given seconds at the given speed
    def drive_for_seconds(self, speed, seconds):
        self.go(speed)
        wait(seconds * 1000)
        self.brake()

    # Drives at the specified speed until stalled
    def drive_until_stalled(self, speed, validation_time=0, validation_speed=0):
        self.go(speed)
        while not self.movement.stalled():
            wait(10)
        self.drive_for_seconds(validation_speed, validation_time)
        self.brake()

    # Drives the motors at different given speeds
    def go_tank(self, left_speed, right_speed):
        self.left_driving_motor.run(left_speed)
        self.right_driving_motor.run(right_speed)

    # Drives both tank motors simultaneously for a given amount of time
    def go_tank_for_seconds(self, left_speed, right_speed, seconds):
        self.left_driving_motor.run_time(left_speed, seconds * 1000, wait=False)
        self.right_driving_motor.run_time(right_speed, seconds * 1000, wait=True)

    # Drives both tank motors simultaneously for a given amount of degrees per motor
    def go_tank_for_mm(self, left_speed, right_speed, mm_left, mm_right):
        circumference = self.wheel_diameter * math.pi
        deg_per_mm = 360 / circumference
        self.left_driving_motor.run_angle(left_speed, mm_left * deg_per_mm, wait=False)
        self.right_driving_motor.run_angle(right_speed, mm_right * deg_per_mm, wait=True)

    # Turns the specified amount of degrees
    def turn(self, degrees, turn_rate=None, turn_acceleration=None):
        default_turn_rate, default_turn_acceleration = None, None

        if turn_rate is not None:
            _, _, default_turn_rate, _ = self.movement.settings()
            self.movement.settings(turn_rate=turn_rate)
        if turn_acceleration is not None:
            _, _, _, default_turn_acceleration = self.movement.settings()
            self.movement.settings(turn_acceleration=turn_acceleration)

        self.movement.turn(degrees)

        if turn_rate is not None or turn_acceleration is not None:
            self.movement.settings(turn_rate=default_turn_rate, turn_acceleration=default_turn_acceleration)

    # Runs left and/or right attachment motor(s) continuously
    def move_attachments(self, left_speed=None, right_speed=None):
        if left_speed is not None:
            self.left_attachment_motor.run(left_speed)
        if right_speed is not None:
            self.right_attachment_motor.run(right_speed)

    # Holds both attachment motors to lock them in place
    def brake_attachments(self):
        self.left_attachment_motor.hold()
        self.right_attachment_motor.hold()

    # Runs attachment motor(s) for a given number of degrees in parallel or sequence
    def move_attachments_for_degrees(self, left_degrees=0, right_degrees=0, speed=500):
        if left_degrees != 0 and right_degrees != 0:
            self.left_attachment_motor.run_angle(speed, left_degrees, wait=False)
            self.right_attachment_motor.run_angle(speed, right_degrees, wait=True)
        elif left_degrees != 0:
            self.left_attachment_motor.run_angle(speed, left_degrees, wait=True)
        elif right_degrees != 0:
            self.right_attachment_motor.run_angle(speed, right_degrees, wait=True)

    # Runs attachment motor(s) for a given amount of seconds
    def move_attachments_for_seconds(self, left_speed=0, right_speed=0, seconds=1):
        self.left_attachment_motor.run_time(left_speed, seconds * 1000, wait=False)
        self.right_attachment_motor.run_time(right_speed, seconds * 1000, wait=True)

    # Runs attachment motor(s) until stalled
    def move_attachments_until_stalled(self, left_speed=None, right_speed=None):
        if left_speed is not None and right_speed is not None:
            self.left_attachment_motor.run_until_stalled(left_speed, wait=False)
            self.right_attachment_motor.run_until_stalled(right_speed, wait=True)
        elif left_speed is not None:
            self.left_attachment_motor.run_until_stalled(left_speed, wait=True)
        elif right_speed is not None:
            self.right_attachment_motor.run_until_stalled(right_speed, wait=True)