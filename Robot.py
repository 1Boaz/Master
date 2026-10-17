import umath
from pybricks.ev3devices import Motor, ColorSensor
from pybricks.hubs import EV3Brick
from pybricks.parameters import Port, Direction
from pybricks.robotics import DriveBase
from pybricks.tools import wait, multitask


class Robot:
    def __init__(self):
        self.hub = EV3Brick()

        # Tune for your robot!
        self.left_driving_motor = Motor(Port.B, positive_direction=Direction.CLOCKWISE)
        self.right_driving_motor = Motor(Port.C, positive_direction=Direction.CLOCKWISE)
        self.left_attachment_motor = Motor(Port.A)
        self.right_attachment_motor = Motor(Port.D)
        self.wheel_diameter = 56
        self.axle_track = 100
        self.movement = DriveBase(self.left_driving_motor, self.right_driving_motor, self.wheel_diameter, self.axle_track)
        self.movement.settings(straight_acceleration=1, turn_acceleration=0.5)

        self.left_color_sensor = ColorSensor(Port.S1)
        self.right_color_sensor = ColorSensor(Port.S4)

    # Starts driving at given speed and turn_rate(deg/s)
    def go(self, speed, turn_rate=0):
        self.movement.drive(speed, turn_rate)

    # Holds both motors, should be used most often to stop
    def brake(self):
        self.left_driving_motor.hold()
        self.right_driving_motor.hold()

    # Drives for given speed and millimetres(mm)
    # NOTICE: this is an asynchronous function remember to await it
    async def drive_for_mm(self, speed, distance):
        self.movement.settings(straight_speed=speed)
        await self.movement.straight(distance)

    # Drives for given seconds at the given speed
    # NOTICE: this is an asynchronous function remember to await it
    async def drive_for_seconds(self, speed, seconds):
        self.go(speed)
        # Wait waits in milliseconds(millis)
        await wait(seconds * 1000)
        self.brake()

    # Drives at the specified speed until the robot motors are stalled
    # If you want to verify the robot got to the end, the validation_time and validation_speed parameters drive the robot after being stalled
    # NOTICE: this is an asynchronous function remember to await it
    async def drive_until_stalled(self, speed, validation_time=0, validation_speed=0):
        self.go(speed)
        while not self.movement.stalled():
            await wait(10)
        await self.drive_for_seconds(validation_speed, validation_time)
        self.brake()

    # Drives the motors at different given speeds
    def go_tank(self, left_speed, right_speed):
        self.left_driving_motor.run(left_speed)
        self.right_driving_motor.run(right_speed)

    # Drives the motors at different speeds for a given amount of time
    # NOTICE: this is an asynchronous function remember to await it
    async def go_tank_for_seconds(self, left_speed, right_speed, seconds):
        # multitask is used here to start both tasks at the same time
        await multitask(
  self.left_driving_motor.run_time(left_speed, seconds * 1000),
            self.right_driving_motor.run_time(right_speed, seconds * 1000),
            race=False, # race=False waits for the other function to stop instead of skipping it
        )

    # Drives the motors at given speeds for a given amount of degrees per motor
    # NOTICE: this is an asynchronous function remember to await it
    async def go_tank_for_mm(self, left_speed, right_speed, mm_left, mm_right):
        # Using the wheel diameter from the __init__ function values to get a deg/mm ratio
        circumference = self.wheel_diameter * umath.pi # Circumference is 360/mm
        deg_per_mm = 360 / circumference # 1 circle is 360 degrees so when dividing 360 by circumference the result is the amount of mm the robot moves per degree
        # multitask is used here to start both tasks at the same time
        await multitask(
            self.left_driving_motor.run_angle(left_speed, mm_left * deg_per_mm),
            self.right_driving_motor.run_angle(right_speed, mm_right * deg_per_mm),
            race=False, # race=False waits for the other function to stop instead of skipping it
        )
