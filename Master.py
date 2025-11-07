from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
hub.system.set_stop_button(Button.BLUETOOTH)

largeMotorLeft = Motor(Port.F, Direction.COUNTERCLOCKWISE)
largeMotorRight = Motor(Port.B)
attachmentMotorLeft = Motor(Port.E)
attachmentMotorRight = Motor(Port.D)
ColorSensorLeft = ColorSensor(Port.C)
colorSesorRight = ColorSensor(Port.A)

basedrive = DriveBase(largeMotorLeft, largeMotorRight, wheel_diameter=62.4, axle_track=72)

class Runs():
    
    def run1():
        basedrive.drive(500, 0)
        wait(500)
        basedrive.stop()

    def run2():
        basedrive.drive(-500, 0)
        wait(500)
        basedrive.stop()

class Master():
    def __init__(self):
        current_run = 1
    def start_run(run_num):

        
if __name__ == "__main__":
    while True:




