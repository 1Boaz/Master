from pybricks.ev3devices import Motor, ColorSensor
from pybricks.hubs import EV3Brick
from pybricks.parameters import Port, Direction
from pybricks.robotics import DriveBase
import _thread
import time

def multitask(functions):
    if not functions:
        return

    active_tasks = len(functions)
    lock = _thread.allocate_lock()

    def wrapper(func, args):
        nonlocal active_tasks
        try:
            func(*args)
        finally:
            with lock:
                active_tasks -= 1

    for function, args in functions:
        _thread.start_new_thread(wrapper, (function, args))

    # Wait until all threads decrement active_tasks to 0
    while True:
        with lock:
            if active_tasks == 0:
                break
        time.sleep(0.01)



class Robot:
    def __init__(self):
        self.hub = EV3Brick()

        # Tune for your robot!
        self.left_driving_motor = Motor(Port.B, positive_direction=Direction.COUNTERCLOCKWISE)
        self.right_driving_motor = Motor(Port.C, positive_direction=Direction.COUNTERCLOCKWISE)
        self.left_attachment_motor = Motor(Port.A, positive_direction=Direction.COUNTERCLOCKWISE)
        self.right_attachment_motor = Motor(Port.D, positive_direction=Direction.COUNTERCLOCKWISE)
        self.wheel_diameter = 62
        self.axle_track = 90
        self.movement = DriveBase(self.left_driving_motor, self.right_driving_motor, self.wheel_diameter, self.axle_track)

        self.left_color_sensor = ColorSensor(Port.S2)
        self.right_color_sensor = ColorSensor(Port.S4)

    # Starts driving at given speed and turn_rate(deg/s)
    def go(self, speed, turn_rate=0):
        self.movement.drive(speed, turn_rate)

    # Holds both motors, should be used most often to stop
    def brake(self):
        self.movement.stop()
        self.left_driving_motor.hold()
        self.right_driving_motor.hold()

    # Drives for given speed and millimetres(mm)
    def drive_for_mm(self, speed, distance, accel = 1000):
        # self.movement.settings(straight_speed=speed)
        self.movement.straight(distance)
        self.brake()

    # Drives for given seconds at the given speed
    def drive_for_seconds(self, speed, seconds):
        self.go(speed)
        # Wait waits in seconds
        time.sleep(seconds)
        self.brake()

    # A setter for the default speed
    def set_default_speed(self, speed):
        self.movement.settings(straight_speed=speed)

    def set_default_acceleration(self, accel):
        self.movement.settings(straight_acceleration=accel)

    # Drives at the specified speed until the robot motors are stalled
    # If you want to verify the robot got to the end, the validation_time and validation_speed parameters drive the robot after being stalled
    def drive_until_stalled(self, speed, validation_time=0, validation_speed=0, threshold=5):
        self.go(speed)
        time.sleep(0.25)
        while (self.left_driving_motor.speed() + self.right_driving_motor.speed()) / 2 > threshold:
            time.sleep(0.025)
        self.drive_for_seconds(validation_speed, validation_time)
        self.brake()

    # Drives the motors at different given speeds
    def go_tank(self, left_speed, right_speed):
        self.left_driving_motor.run(left_speed)
        self.right_driving_motor.run(right_speed)

    # Drives the motors at different speeds for a given amount of time
    def go_tank_for_seconds(self, left_speed, right_speed, seconds):
        self.left_driving_motor.run_time(left_speed, seconds * 1000, wait=False)
        self.right_driving_motor.run_time(right_speed, seconds * 1000)
        self.brake()

    # Drives the motors at given speeds for a given amount of degrees per motor
    def go_tank_for_mm(self, left_speed, right_speed, mm_left, mm_right):
        # Using the wheel diameter from the __init__ function values to get a deg/mm ratio
        circumference = self.wheel_diameter * 3.141596 # Circumference is 360/mm
        deg_per_mm = 360 / circumference # 1 circle is 360 degrees so when dividing 360 by circumference the result is the amount of mm the robot moves per degree
        self.left_driving_motor.run_angle(left_speed, mm_left * deg_per_mm, wait=False)
        self.right_driving_motor.run_angle(right_speed, mm_right * deg_per_mm)

    # Turns the specified amount of degrees with the potential parameters speed(deg/s) and acceleration
    def turn(self, degrees, rate=None, acceleration=None):
        self.movement.settings(turn_acceleration=acceleration, turn_rate=rate)

        # Turning with settings set before
        self.movement.turn(degrees)
        self.brake()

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
    def move_attachments_for_degrees(self, left_degrees=0, right_degrees=0, speed=500):
        multitask([(self.right_attachment_motor.run_angle, (speed, right_degrees)), (self.left_attachment_motor.run_angle, (speed, left_degrees))])

    # Runs attachment motor(s) for a given amount of seconds
    def move_attachments_for_seconds(self, seconds, left_speed, right_speed):
        self.left_attachment_motor.run_time(left_speed, seconds * 1000, wait=False)
        self.right_attachment_motor.run_time(right_speed, seconds * 1000, wait=True)

    # Runs attachment motor(s) until stalled (great for zeroing arms/mechanisms against a hard stop)
    def move_attachments_until_stalled(self, left_speed=None, right_speed=None):
        tasks = []
        if left_speed is not None:
            tasks.append((self.left_attachment_motor.run_until_stalled, (left_speed, )))
        if right_speed is not None:
            tasks.append((self.right_attachment_motor.run_until_stalled, (right_speed, )))
        multitask(tasks)