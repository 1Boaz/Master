from pybricks.parameters import Stop;from pybricks.tools import wait, multitask;from Robot import Robot


async def run1(robot):
    robot.turn_to(-45.0)
    robot.movement.straight(141.4213562373095, then=Stop.HOLD, wait=True)
    robot.turn_to(-45.0)
    await multitask(
        robot.movement.straight(141.4213562373095, then=Stop.HOLD, wait=True),
        robot.attachmentMotorLeft.run_angle(50.0, -360.0, then=Stop.HOLD, wait=True),
    )
    await wait(1000)
    robot.turn_to(134.96135615291354)
    robot.movement.straight(399.1162139164694, then=Stop.HOLD, wait=True)
