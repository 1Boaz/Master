from pybricks.hubs import EV3Brick
from pybricks.parameters import Direction, Port
from pybricks.ev3devices import Motor, ColorSensor
from pybricks.robotics import DriveBase
from pybricks.tools import wait, multitask

class Robot:
    def __init__(self):
        self.hub = EV3Brick()

        try:
            # Large motors, change ports as needed
            self.large_motor_right = Motor(Port.B, Direction.COUNTERCLOCKWISE)
            self.large_motor_left = Motor(Port.C, Direction.COUNTERCLOCKWISE)
            # Attachment motors, change ports as needed
            self.attachment_motor_right = Motor(Port.A, Direction.CLOCKWISE)
            self.attachment_motor_left = Motor(Port.D, Direction.CLOCKWISE)
            # Drivebase, change only 'wheel_diameter' and 'axle_track'
            self.wheel_diameter = 62.4
            self.axle_track = 83
            self.movement = DriveBase(self.large_motor_left, self.large_motor_right, wheel_diameter=62.4, axle_track=83)
            # Color sensors, change ports as needed
            self.Color_sensor_right = ColorSensor(Port.S1)
            self.Color_sensor_left = ColorSensor(Port.S4)
        except:
            self.hub.screen.draw_text(50, 10, "Check cables")


    def go(self, speed, turn_rate=0):
        self.movement.drive(speed, turn_rate)
    
    def brake(self):
        self.movement.hold()

    def set_speed(self, speed):
        self.movement.settings(straight_speed=speed)

    def set_acceleration(self, accel):
        self.movement.settings(straight_acceleration=accel)

    def set_turn_speed(self, speed):
        self.movement.settings(turn_rate=speed)

    def set_turn_acceleration(self, accel):
        self.movement.settings(turn_acceleration=accel)

    async def drive_for_seconds(self, speed, seconds):
        self.go(speed)
        await wait(seconds * 1000)
        self.hold()

    async def drive_for_mm(self, mm):
        await self.movement.straight(mm)

    async def drive_until_stalled(self, speed, limit=None):
        await multitask(self.large_motor_right.run_until_stalled(speed, duty_limit=limit), self.large_motor_left.run_until_stalled(speed, duty_limit=limit))
    
    def go_tank(self, right_speed, left_speed):
        self.large_motor_left.run(left_speed)
        self.large_motor_right.run(right_speed)

    async def drive_tank_for_seconds(self, right_speed, left_speed, seconds):
        self.go_tank(right_speed, left_speed)
        await wait(seconds * 1000)
        self.brake()

    async def turn(self, angle):
        await self.movement.turn(angle)

    async def move_attachments(self, right_speed, left_speed):
        self.attachment_motor_right.run(right_speed)
        self.attachment_motor_left.run(left_speed)

    def brake_attachments(self):
        self.attachment_motor_right.hold()
        self.attachment_motor_left.hold()

    async def move_attachments_for_seconds(self, right_speed, left_speed, seconds):
        await multitask(self.attachment_motor_right.run_time(right_speed, seconds * 1000), self.attachment_motor_left.run_time(left_speed, seconds * 1000))

    async def move_attachments_for_degrees(self, right_speed, left_speed, degrees_right, degrees_left):
        await multitask(self.attachment_motor_right.run_angle(right_speed, degrees_right), self.attachment_motor_left.run_angle(left_speed, degrees_left))

    async def move_attachments_until_stalled(self, right_speed, left_speed, limit=None):
        await multitask(self.attachment_motor_right.run_until_stalled(right_speed, duty_limit=limit), self.attachment_motor_left.run_until_stalled(left_speed, duty_limit=limit))