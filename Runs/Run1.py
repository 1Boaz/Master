from Robot import wait_secs


def run1(robot):
    robot.go(50, 0)
    wait_secs(0.5)
    robot.BaseDrive.stop()
