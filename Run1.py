from pybricks.parameters import Stop;from pybricks.tools import wait;from Robot import Robot


def run1(robot):
    robot.drive_base.turn(-89.70588237474075, then=Stop.HOLD, wait=True, absolute=True)
    robot.drive_base.straight(573.9152018633054, then=Stop.HOLD, wait=True)
    wait(1000)
    robot.drive_base.turn(-4.4716970421916, then=Stop.HOLD, wait=True, absolute=True)
    robot.drive_base.straight(1200.1950032827663, then=Stop.HOLD, wait=True)
    robot.attachmentMotorLeft.run_angle(50.0, 360.0, then=Stop.HOLD, wait=True)
    wait(1000)
    robot.drive_base.turn(20.91481571843874, then=Stop.HOLD, wait=True, absolute=True)
    robot.drive_base.straight(670.8278821799307, then=Stop.HOLD, wait=True)
    robot.attachmentMotorRight.run_angle(50.0, 360.0, then=Stop.HOLD, wait=True)
