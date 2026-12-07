from Robot import Robot
from pybricks.tools import wait

async def run1(robot: Robot):
    await robot.movement.move_by(100, 100)