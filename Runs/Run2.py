from Robot import wait_secs


def run2(self):
    self.Robot.go(-50, 0)
    wait_secs(0.5)
    self.Robot.BaseDrive.stop()
