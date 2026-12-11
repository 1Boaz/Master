from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor, ColorSensor, GyroSensor, InfraredSensor, TouchSensor, UltrasonicSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from Robot import Robot
import umath

robot = Robot()

def wait_until_relesed(robot: Robot, button):
    while button in robot.hub.buttons.pressed():
        wait(10)

actions = ["Straight", "Turn", "Attachment Motors"]
current_mode_i = 0

print("""
from Robot import Robot
from pybricks.tools import wait

async def run_(robot: Robot):""")

deg_per_mm = (umath.pi * robot.wheel_diameter) / 360

robot.hub.screen.clear()
robot.hub.screen.draw_text(20, 10, actions[current_mode_i])
while True:
    pressed = robot.hub.buttons.pressed()
    wait(10)

    if Button.LEFT in pressed:
        wait_until_relesed(robot, Button.LEFT)
        current_mode_i -= 1
        if current_mode_i < 0:
            current_mode_i = 2
        robot.hub.screen.clear()
        robot.hub.screen.draw_text(20, 10, actions[current_mode_i])
    elif Button.RIGHT in pressed:
        wait_until_relesed(robot, Button.RIGHT)
        current_mode_i += 1
        if current_mode_i > 2:
            current_mode_i = 0
        robot.hub.screen.clear()
        robot.hub.screen.draw_text(20, 10, actions[current_mode_i])
    elif Button.CENTER in pressed:
        robot.large_motor_right.reset_angle(0)
        robot.large_motor_left.reset_angle(0)
        robot.attachment_motor_right.reset_angle(0)
        robot.attachment_motor_left.reset_angle(0)
        wait_until_relesed(robot, Button.CENTER)

        while not Button.CENTER in robot.hub.buttons.pressed():
            wait(10)
        
        wait_until_relesed(robot, Button.CENTER)
        
        if actions[current_mode_i] == "Straight":
            avg_deg = (robot.large_motor_right.angle() + robot.large_motor_left.angle()) / 2
            dist = deg_per_mm * avg_deg
            print(f"    await robot.drive_for_mm({dist})")
        elif actions[current_mode_i] == "Turn":
            right_mm = robot.large_motor_right.angle() * deg_per_mm
            left_mm = robot.large_motor_left.angle() * deg_per_mm
            turn_deg = (((left_mm - right_mm) / robot.axle_track) * 180) / umath.pi
            print(f"    await robot.turn({turn_deg})")
        elif actions[current_mode_i] == "Attachment Motors":
            print(f"    await robot.move_attachments_for_degrees(300, 300, {robot.attachment_motor_right.angle()}, {robot.attachment_motor_left.angle()})")