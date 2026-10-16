import umath
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Button, Direction, Port, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, multitask, StopWatch


class Robot:
    # __init__ function for setup of motors and sensors(change ports if needed)
    def __init__(self):
        self.hub = PrimeHub()
        self.hub.system.set_stop_button(Button.BLUETOOTH)

        self.largeMotorLeft = Motor(Port.F, Direction.COUNTERCLOCKWISE)
        self.largeMotorRight = Motor(Port.B)
        self.attachmentMotorLeft = Motor(Port.E)
        self.attachmentMotorRight = Motor(Port.D)
        self.ColorSensorLeft = ColorSensor(Port.C)
        self.ColorSensorRight = ColorSensor(Port.A)

        self.movement = DriveBase(self.largeMotorLeft, self.largeMotorRight, wheel_diameter=62.4, axle_track=72)
        self.movement.settings(to_percentage(75, True), 750, 150, 750)
        self.movement.use_gyro(True)

    # Starts driving at a specified speed(at percentage %) and steer(defaults to 0)
    def go(self, speed, steer=0):
        self.movement.drive(to_percentage(speed, True), steer)

    def stop(self):
        self.largeMotorLeft.hold()
        self.largeMotorRight.hold()

    # Starts driving at a specified speed(at percentage %) and steer(defaults to 0) stops after the specified amount of seconds
    async def go_for_seconds(self, speed, seconds, steer=0):
        self.movement.drive(to_percentage(speed, True), steer)
        await wait(seconds * 1000)
        self.movement.stop()


    # Starts driving at a specified speed(at percentage %) and steer and stops after the specified amount of degrees
    async def go_for_degrees(self, speed, degrees, steer=0):
        self.largeMotorRight.reset_angle(0)
        self.largeMotorLeft.reset_angle(0)
        self.movement.drive(to_percentage(speed, True), steer)
        if degrees < 0:
            while self.largeMotorRight.angle() > degrees and self.largeMotorLeft.angle() > degrees:
                await wait(10)
        else:
            while self.largeMotorRight.angle() < degrees and self.largeMotorLeft.angle() < degrees:
                await wait(10)
        self.movement.stop()

    # Starts driving at a specified speed(at percentage %) for each wheel and steer(default to 0)
    def go_tank(self, right_speed, left_speed):
        self.largeMotorRight.run(to_percentage(right_speed, True))
        self.largeMotorLeft.run(to_percentage(left_speed, True))

    # Starts driving at a specified speed(at percentage %) for each wheel and stops after the specified amount of seconds for each wheel
    async def go_tank_for_seconds(self, right_speed, left_speed, right_seconds, left_seconds):
        await multitask(
        self.largeMotorLeft.run_time(to_percentage(left_speed, True), left_seconds * 1000, wait=True, then=Stop.HOLD),
        self.largeMotorRight.run_time(to_percentage(right_speed, True), right_seconds * 1000, wait=True, then=Stop.HOLD)
        )

    # Starts driving at a specified speed(at percentage %) for each wheel and stops after the specified amount of degrees for each wheel
    async def go_tank_for_degrees(self, right_speed, left_speed, right_distance, left_distance):
        await multitask(
        self.largeMotorRight.run_angle(to_percentage(right_speed, True), right_distance, wait=True, then=Stop.HOLD),
        self.largeMotorLeft.run_angle(to_percentage(left_speed, True), left_distance, wait=True, then=Stop.HOLD)
        )

    # Turns with PID, inputs are with defaults recommended to tune them
    async def turn_to(self, target, KP=0.5, KI=0.01, KD=0.1, threshold=0.5):
        timer = StopWatch()
        timer.reset()

        previous_time = timer.time()
        previous_error = 0
        integrator = 0

        while True:
            current_heading = self.hub.imu.heading()

            # Keep the error between -180 and +180 degrees.
            error = target - current_heading
            error = (error + 180) % 360 - 180

            if umath.fabs(error) <= threshold:
                break

            current_time = timer.time()
            dt = (current_time - previous_time) / 1000

            # Avoid division by zero.
            if dt <= 0:
                dt = 0.001

            integrator += error * dt
            derivative = (error - previous_error) / dt

            correction = (
                    KP * error
                    + KI * integrator
                    + KD * derivative
            )

            # Limit motor speed.
            correction = max(-1050, min(1050, correction))

            # Run motors at opposite directions
            self.largeMotorLeft.run(correction)
            self.largeMotorRight.run(-correction)

            previous_error = error
            previous_time = current_time

            await wait(10)

        self.stop()

    # Used to square(align) on a line
    async def line_squaring(self, speed: int, start_from_white: bool, times=3, delay=0.5, right_threshold=20, left_threshold=20):
        # Repeats the squaring a number of times
        for _ in range(times):
            # Starts diving at the specified speed
            current_speed = to_percentage(speed, True)
            self.largeMotorLeft.run(current_speed)
            self.largeMotorRight.run(current_speed)

            # Checks which function to use
            if start_from_white:
                # Starts both motor tasks
                right_task = self._wait_for_line_white(self.ColorSensorRight, self.largeMotorRight, delay, right_threshold)
                left_task = self._wait_for_line_white(self.ColorSensorLeft, self.largeMotorLeft, delay, left_threshold)
            else:
                # Starts both motor tasks
                right_task = self._wait_for_line_black(self.ColorSensorRight, self.largeMotorRight, delay, right_threshold)
                left_task = self._wait_for_line_black(self.ColorSensorLeft, self.largeMotorLeft, delay, left_threshold)

            # Awaits for the tasks to complete
            await multitask(
                right_task,
                left_task
            )

            # Give the robot a moment to physically settle
            await wait(0.1 * 1000)

            # Reverses the motion for the next pass
            speed *= -1
            start_from_white = not start_from_white

        # After all alignment passes are done, stop the robot completely.
        self.movement.stop()


    # Stops the motor when the sensor reflection is under the threshold(dark color probably black)
    @staticmethod
    async def _wait_for_line_black(color_sensor: ColorSensor, motor: Motor, delay: float, threshold: int):
        # The loop waits for the color sensor to see the black part of the line
        while color_sensor.reflection() > threshold:
            # Delay to not overload the processor with checks
            await wait(delay * 1000)
        motor.hold()

    # Stops the motor when the sensor reflection is above the threshold(light color probably white)
    @staticmethod
    async def _wait_for_line_white(color_sensor: ColorSensor, motor: Motor, delay: float, threshold: int):
        # The loop waits for the color sensor to see the white part of the line
        while color_sensor.reflection() < threshold:
            # Delay to not overload the processor with checks
            await wait(delay * 1000)
        motor.hold()


# A helper function to convert from percentage
def to_percentage(speed: float, is_large: bool) -> float:
    if is_large:
        return 1050 / 100 * speed
    else:
        return 1100 / 100 * speed
