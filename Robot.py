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

    # Turns the specified amount of degrees with the potential parameters speed(deg/s) and acceleration
    # NOTICE: this is an asynchronous function remember to await it
    async def turn(self, degrees, turn_rate=None, turn_acceleration=None):
        # If one of the parameters is not empty, update the settings and save the default for later reassign
        if turn_rate is not None:
            _, _, default_turn_rate, _ = self.movement.settings()
            self.movement.settings(turn_rate=turn_rate)
        if turn_acceleration is not None:
            _, _, _, default_turn_acceleration = self.movement.settings()
            self.movement.settings(turn_acceleration=turn_acceleration)

        # Turning with settings set before
        await self.movement.turn(degrees)

        # Set the values back to their defaults
        self.movement.settings(turn_rate=default_turn_rate, turn_acceleration=default_turn_acceleration)

    # Runs left and/or right attachment motor(s) continuously at specified speed(s)
    def move_attachments(self, left_speed=None, right_speed=None):
        if left_speed is not None:
            self.left_attachment_motor.run(left_speed)
        if right_speed is not None:
            self.right_attachment_motor.run(right_speed)

    # Holds both attachment motors to lock them in place
    def brake_attachments(self):
        self.left_attachment_motor.hold()
        self.right_attachment_motor.hold()

    # Runs attachment motor(s) for a given number of degrees
    # NOTICE: this is an asynchronous function remember to await it
    async def move_attachments_for_degrees(self, left_degrees=0, right_degrees=0, speed=500):
        tasks = []
        if left_degrees != 0:
            tasks.append(self.left_attachment_motor.run_angle(speed, left_degrees))
        if right_degrees != 0:
            tasks.append(self.right_attachment_motor.run_angle(speed, right_degrees))

        if tasks:
            if len(tasks) == 1:
                await tasks[0]
            else:
                await multitask(*tasks, race=False)

    # Runs attachment motor(s) for a given amount of seconds
    # NOTICE: this is an asynchronous function remember to await it
    async def move_attachments_for_seconds(self, left_speed=0, right_speed=0, seconds=1):
        await multitask(
            self.left_attachment_motor.run_time(left_speed, seconds * 1000),
            self.right_attachment_motor.run_time(right_speed, seconds * 1000),
            race=False,
        )

    # Runs attachment motor(s) until stalled (great for zeroing arms/mechanisms against a hard stop)
    # NOTICE: this is an asynchronous function remember to await it
    async def move_attachments_until_stalled(self, left_speed=None, right_speed=None):
        tasks = []
        if left_speed is not None:
            tasks.append(self.left_attachment_motor.run_until_stalled(left_speed))
        if right_speed is not None:
            tasks.append(self.right_attachment_motor.run_until_stalled(right_speed))

        if tasks:
            if len(tasks) == 1:
                await tasks[0]
            else:
                await multitask(*tasks, race=False)