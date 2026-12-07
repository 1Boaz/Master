# save drivebase settings on start and reset them on each run
from Robot import Robot
from pybricks.tools import run_task, wait, multitask
from pybricks.parameters import Button, Color
from Run1 import run1

robot = Robot()
defaults = robot.movement.settings()

async def background_run_process(run_number, robot: Robot):
    robot.hub.light.animate((Color.RED, Color.YELLOW), 250)
    robot.hub.screen.clear()
    robot.hub.screen.draw_text(20, 10, f"Running: {str(run_number)}")

    while not Button.CENTER in robot.hub.buttons.pressed():
        await wait(20)

async def wait_until_relesed(robot: Robot, button):
    while button in robot.hub.buttons.pressed():
        await wait(10)

async def main():
    current_run = 1
    num_of_runs = 5

    robot.hub.screen.draw_text(20, 10, f"Run: {str(current_run)}")
    robot.hub.light.animate((Color.GREEN, Color.BLACK), 300)

    while True:
        pressed = robot.hub.buttons.pressed()

        if Button.DOWN in pressed:
            await wait_until_relesed(robot, Button.DOWN)
            robot.movement.settings(defaults[0], defaults[1], defaults[2], defaults[3])
            if current_run == 1:
                await multitask(run1(robot), background_run_process(current_run, robot), race=True)
                current_run += 1

                robot.hub.light.animate((Color.GREEN, Color.BLACK), 300)
                robot.hub.screen.clear()
                robot.hub.screen.draw_text(20, 10, f"Run: {str(current_run)}")

        elif Button.LEFT in pressed:
            await wait_until_relesed(robot, Button.LEFT)
            current_run -= 1
            if current_run <= 0:
                current_run = num_of_runs
            robot.hub.screen.clear()
            robot.hub.screen.draw_text(20, 10, f"Run: {str(current_run)}")


        elif Button.RIGHT in pressed:
            await wait_until_relesed(robot, Button.RIGHT)
            current_run += 1
            if current_run > num_of_runs:
                current_run = 1
            robot.hub.screen.clear()
            robot.hub.screen.draw_text(20, 10, f"Run: {str(current_run)}")


run_task(main())