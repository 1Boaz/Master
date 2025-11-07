from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Direction, Port
from pybricks.robotics import DriveBase
from pybricks.tools import wait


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

        self.BaseDrive = DriveBase(self.largeMotorLeft, self.largeMotorRight, wheel_diameter=62.4, axle_track=72)

    # Starts driving at a specified speed(at percentage %) and steer(default to 0)
    def go(self, speed, steer):
        # Sets the steer default to 0
        if steer is None:
            steer = 0
        self.BaseDrive.drive(to_percentage(speed, True), steer)


# A helper function to convert and wait from seconds to milliseconds
def wait_secs(time: float):
    wait(time*1000)


# A helper function to convert from percentage
def to_percentage(speed: int, is_large: bool) -> float:
    if is_large:
        return 1050 / 100 * speed
    else:
        return 1100 / 100 * speed
