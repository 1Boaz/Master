from pybricks.tools import run_task, wait, multitask
from pybricks.hubs import PrimeHub
from pybricks.parameters import Button, Color
import Run1, Run2, Run3, Run4, Run5, Run6, Run7, Robot


hub = PrimeHub()
robot = Robot.Robot()
run_index = 0
runs = [
    Run1.run1,
    Run2.run2,
    Run3.run3,
    Run4.run4,
    Run5.run5,
    Run6.run6,
    Run7.run7,
]


async def terminate_run():
    while not any(hub.buttons.pressed()):
        await wait(10)


async def indicate_run_stalled():
    while True:
        while robot.largeMotorLeft.stalled() or robot.largeMotorRight.stalled() or robot.attachmentMotorLeft.stalled() or robot.attachmentMotorRight.stalled():
            robot.hub.light.blink(Color.RED)
            await wait(250)


async def battery_check():
    battery_mv = hub.battery.voltage()
    if battery_mv < 100:
        while not any(hub.buttons.pressed()):
            await wait(10)


async def main():
    global run_index

    hub.system.set_stop_button((Button.CENTER, Button.BLUETOOTH))
    hub.display.number(runs[run_index])

    await battery_check()

    while True:
        pressed = []
        while not any(pressed):
            pressed = hub.buttons.pressed()
            await wait(10)

        while any(hub.buttons.pressed()):
            await wait(10)

        if Button.CENTER in pressed:
            robot.hub.imu.reset_heading(0)
            robot.largeMotorLeft.reset_angle(0)
            robot.largeMotorRight.reset_angle(0)
            robot.attachmentMotorLeft.reset_angle(0)
            robot.attachmentMotorRight.reset_angle(0)

            await multitask(terminate_run(),
                            indicate_run_stalled(),
                            runs[run_index](robot),
                            race=True)

            run_index = (run_index + 1) % len(runs)
            hub.display.number(run_index + 1)

        elif Button.RIGHT in pressed:
            run_index = (run_index + 1) % len(runs)
            hub.display.number(run_index + 1)

        elif Button.LEFT in pressed:
            run_index = (run_index - 1) % len(runs)
            hub.display.number(run_index + 1)


run_task(main())