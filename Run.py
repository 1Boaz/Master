from Robot import Robot
import time

def run1(robot):
    robot.go(100, 0)
    time.sleep(2)
    robot.brake()