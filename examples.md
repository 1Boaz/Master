***

# Robot Function Examples

This file explains every custom function and commonly used pattern for an FLL robot.

### How to access the normal Pybricks functions
Sometimes you need to use a function that is not coded in the `Robot` class (for example: displaying on the screen, moving with the `DriveBase` native functions, or making a sound). For that, we made sure to expose the following variables:

*   **hub**: A PrimeHub object.
*   **largeMotorLeft**: A motor instance with the `largeMotorLeft` port.
*   **largeMotorRight**: A motor instance with the `largeMotorRight` port.
*   **attachmentMotorLeft**: A motor instance with the `attachmentMotorLeft` port.
*   **attachmentMotorRight**: A motor instance with the `attachmentMotorRight` port.
*   **ColorSensorLeft**: A color sensor instance pointing to `ColorSensorLeft`.
*   **ColorSensorRight**: A color sensor instance pointing to `ColorSensorRight`.
*   **movement**: A `DriveBase` object for controlling the robot's movement.

### Example:
```python
def accessing_pybricks_functions(robot):
    robot.movement.drive(1000, 0)
```

## Understanding `async` and `await`

*   An `async` function has the ability to be paused and resumed.
*   The `await` keyword is used to call and **wait** for an `async` function to complete.
*   You can only use `await` inside another `async` function.

This allows the robot to perform multiple actions at once (like running two motors for different times) and ensures your program waits for those complex actions to finish before moving on.

## Example of `stop()`

### Stops the motors and holds them in place, best for accuracy and to minimize slipping.

```python
def run_stop_example(robot):
    robot.stop()
```

## Example of `go()`

### Drives forward at 50% speed and does not stop on its own.

```python
from pybricks.tools import wait

def run_go_example(robot):
    # Starts the robot moving
    robot.go(50)

    # The program waits here for 2 seconds while the robot continues to drive
    # wait accepts time input as milliseconds(second/1000)
    # so when using seconds as time input remember to multiply by a thousand once
    wait(2 * 1000)

    # You must explicitly stop the robot
    robot.stop()
```

## Example of `go_for_seconds()`

### Drives forward at 30% speed for exactly 2.5 seconds.

```python
async def run_go_for_seconds_example(robot):
    # This single command handles starting, waiting, and stopping
    await robot.go_for_seconds(speed=30, seconds=2.5)
```

## Example of `go_for_degrees()`

### Drives forward at 40% speed until the motors rotate 360 degrees (1 full rotation).

```python
async def run_go_for_degrees_example(robot):
    # Useful for moving a precise distance based on wheel rotations
    await robot.go_for_degrees(40, 360)
```

## Example of `go_tank()`

### Starts a pivot turn that does not stop on its own. The right motor moves forward at 30% speed and the left motor moves backward at 30%.

```python
from pybricks.tools import wait

async def run_go_tank_example(robot):
    # Starts the turn
    robot.go_tank(right_speed=30, left_speed=-30)

    # Let the robot turn for 1.5 seconds
    # wait accepts time input as milliseconds(second/1000)
    # so when using seconds as time input remember to multiply by a thousand once
    await wait(1.5 * 1000)

    # You must explicitly stop the robot
    robot.stop()
```

---

## Example of `go_tank_for_seconds()`

### Drives in a curve for 3 seconds by running the right motor at 50% speed and the left motor at 25%. The program will wait for the full 3 seconds before continuing.

```python
# This function must be async to use 'await'
async def run_go_tank_for_seconds_example(robot):
    # 'await' tells the program to wait here until the robot has
    # finished its 3-second movement.
    await robot.go_tank_for_seconds(right_speed=50, left_speed=25, right_seconds=3, left_seconds=3)
```
## Example of `go_tank_for_degrees()`

### Executes a precise pivot turn by rotating the right motor backward 360 degrees and the left motor forward 360 degrees.

```python
# This function must be async to use 'await'
async def run_go_tank_for_degrees_example(robot):
    # 'await' tells the program to wait here until both motors
    # have completed their full rotations.
    await robot.go_tank_for_degrees(right_speed=40, left_speed=40, right_distance=-360, left_distance=360)
```

## Example of `turn_to()`

### Rotates the robot precisely **to** a target heading (in degrees) using a PID controller and the built-in gyro.

```python
# This function must be async to use 'await'
async def run_turn_to_example(robot):
    # Turns the robot to face 90 degrees absolute heading
    await robot.turn_to(target=90, KP=0.5, KI=0.01, KD=0.1, threshold=0.5)

    print("Target heading reached!")
```

## Example of `line_squaring()`

### Aligns the robot perfectly perpendicular to a line that is half-black and half-white. This is a very common and useful maneuver in FLL.

This is an advanced `async` function that uses multitasking internally to achieve a precise alignment. It works by driving forward until both sensors see the line, then driving backward until they see the edge again, repeating this process for high accuracy.

**Important:** Before using this function, you must calibrate your sensors to find the correct `threshold` value.

```python
# This function must be async to use 'await'
async def run_line_squaring_example(robot):
    # 'await' tells the program to wait until the robot has finished
    # its entire multistep alignment process.
    await robot.line_squaring(speed=20, start_from_white=True, times=3, right_threshold=50, left_threshold=50)

    # The robot is now perfectly straight on the line
```

## Example of Multitasking (`await multitask`)

### Drives the robot forward 200mm while simultaneously running an attachment motor.

The most powerful feature of `async` and `await` is multitasking. This is perfect for driving while operating an attachment.

```python
from pybricks.tools import multitask
from pybricks.parameters import Stop
from Robot import to_percentage # Import the helper function

async def run_multitasking_example(robot):
    # await multitask() runs all commands at the same time
    # and waits for ALL of them to finish.
    await multitask(
        # Task 1: Drive the base straight for 200mm
        robot.movement.straight(200),

        # Task 2: Run the left attachment motor 90 degrees at 75% speed
        robot.attachmentMotorLeft.run_angle(
            speed=to_percentage(75, False),
            rotation_angle=90,
            then=Stop.HOLD
        )
    )

    # This line will only run after the robot has stopped driving AND
    # the attachment motor has finished rotating.
    print("Action complete!")
```