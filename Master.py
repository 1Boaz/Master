from pybricks.parameters import Button
from pybricks.tools import wait, run_task

from Runs import Run1, Run2
from Robot import Robot


# Class to contain the runs
class Runs:
    # Initializes a Robot instance
    def __init__(self):
        self.Robot = Robot()

    # Defines/Imports run 1 in the Runs class
    def run1(self):
        Run1.run1(self.Robot)

    # Defines/Imports run 2 in the Runs class
    async def run2(self):
        await Run2.run2(self.Robot)


# Class to contain Master logic
class Master:
    # Sets current_run to 1, initializes Runs instance and displays
    def __init__(self):
        self.current_run = 1
        self.runs = Runs()
        self.runs.Robot.hub.display.number(self.current_run)

    # Main logic for the Master
    async def main(self):
        # Don`t stop until program is terminated
        while True:
            pressed = self.runs.Robot.hub.buttons.pressed()
            # Checks which buttons were pressed
            if pressed in Button.LEFT:
                # Goes back by 1 run
                self.current_run -= 1
                # Bound checking
                if self.current_run <= 0:
                    self.current_run = 2
                # Waits until released
                while self.runs.Robot.hub.buttons.pressed():
                    await wait(10)
                # Updates the Display
                self.runs.Robot.hub.display.number(self.current_run)
            elif pressed in Button.RIGHT:
                # Goes forward by 1 run
                self.current_run += 1
                # Bound checking
                if self.current_run >= 2:
                    self.current_run = 1
                # Waits until released
                while self.runs.Robot.hub.buttons.pressed():
                    await wait(10)
                # Updates the Display
                self.runs.Robot.hub.display.number(self.current_run)
            elif pressed == Button.CENTER:
                await self.call_run()

    async def call_run(self) -> None:
        # Matches the current run and runs it
        match self.current_run:
            case 1:
                self.runs.run1()
            case 2:
                await self.runs.run2()
            # Default case if none of the above matched
            case _:
                self.current_run = 1


# Async main function for allowance of async runs
async def main():
    master = Master()
    await master.main()

if __name__ == "__main__":
    run_task(main())

