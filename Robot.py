from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Direction, Port, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, multitask


class Robot:
    # __init__ function for setup of motors and sensors(change ports if needed)
    def __init__(self):
        self.hub = PrimeHub()
        self.hub.system.set_stop_button(Button.BLUETOOTH)

        self.largeMotorLeft = Motor(Port.F, Direction.COUNTERCLOCKWISE)
        self.largeMotorRight = Motor(Port.B)
        self.attachmentMotorLeft = Motor(Port.E)
        self.attachmentMotorRight = Motor(Port.D)
        self.ColorSensorLeft = ColorSensor(Port.C)
        self.colorSensorRight = ColorSensor(Port.A)

        self.movement = DriveBase(self.largeMotorLeft, self.largeMotorRight, wheel_diameter=62.4, axle_track=72)
        self.movement.settings(to_percentage(75, True), 750, 150, 750)

    # Starts driving at a specified speed(at percentage %) and steer(defaults to 0)
    def go(self, speed, steer=0):
        self.movement.drive(to_percentage(speed, True), steer)

    # Starts driving at a specified speed(at percentage %) and steer(defaults to 0) stops after the specified amount of seconds
    def go_for_seconds(self, speed, seconds, steer=0):
        self.movement.drive(to_percentage(speed, True), steer)
        wait_secs(seconds)
        self.movement.stop()

    # Starts driving at a specified speed(at percentage %) and steer and stops after the specified amount of degrees
    def go_for_degrees(self, speed, degrees, steer=0):
        self.largeMotorRight.reset_angle(0)
        self.largeMotorLeft.reset_angle(0)
        self.movement.drive(to_percentage(speed, True), steer)
        if degrees < 0:
            while self.largeMotorRight.angle() > degrees and self.largeMotorLeft.angle() > degrees:
                pass
        else:
            while self.largeMotorRight.angle() < degrees and self.largeMotorLeft.angle() < degrees:
                pass
        self.movement.stop()

    # Starts driving at a specified speed(at percentage %) for each wheel and steer(default to 0)
    def go_tank(self, right_speed, left_speed):
        self.largeMotorRight.run(to_percentage(right_speed, True))
        self.largeMotorLeft.run(to_percentage(left_speed, True))

    # Starts driving at a specified speed(at percentage %) for each wheel and stops after the specified amount of seconds for each wheel
    async def go_tank_for_seconds(self, right_speed, left_speed, right_seconds, left_seconds):
        await multitask(
        self.largeMotorLeft.run_time(to_percentage(left_speed, True), left_seconds * 1000, wait=True, then=Stop.HOLD),
        self.largeMotorRight.run_time(to_percentage(right_speed, True), right_seconds * 1000, wait=True, then=Stop.HOLD)
        )

    # Starts driving at a specified speed(at percentage %) for each wheel and stops after the specified amount of degrees for each wheel
    async def go_tank_for_degrees(self, right_speed, left_speed, right_distance, left_distance):
        await multitask(
        self.largeMotorRight.run_angle(to_percentage(right_speed, True), right_distance, wait=True, then=Stop.HOLD),
        self.largeMotorLeft.run_angle(to_percentage(left_speed, True), left_distance, wait=True, then=Stop.HOLD)
        )


# A helper function to convert and wait from seconds to milliseconds
def wait_secs(time: float):
    wait(time*1000)


# A helper function to convert from percentage
def to_percentage(speed: float, is_large: bool) -> float:
    if is_large:
        return 1050 / 100 * speed
    else:
        return 1100 / 100 * speed
