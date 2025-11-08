from Robot import wait_secs, to_percentage
from pybricks.tools import multitask


async def run2(robot):
    robot.go(-50, 0)
    motors = multitask(
        robot.attachmentMotorRight.run_angle(to_percentage(100, False), 90),
        robot.attachmentMotorLeft.run_angle(to_percentage(-100, False), 90),
    )
    wait_secs(0.5)
    robot.BaseDrive.stop()
    await motors
