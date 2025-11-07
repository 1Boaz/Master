from pybricks.parameters import Button
from pybricks.tools import wait

from Runs import Run1, Run2
from Robot import Robot


# Class to contain the runs
class Runs:
    # Initializes a Robot instance
    def __init__(self):
        self.Robot = Robot()

    # Defines/Imports run 1 in the Runs class
    def run1(self):
        Run1.run1(self)

    # Defines/Imports run 2 in the Runs class
    def run2(self):
        Run2.run2(self)


# Class to contain Master logic
class Master:
    # Sets current_run to 1, initializes Runs instance and displays
    def __init__(self):
        self.current_run = 1
        self.runs = Runs()
        self.runs.Robot.hub.display.number(self.current_run)

    # Main logic for the Master
    def main(self):
        # Don`t stop until program is terminated
        while True:
            # Checks which buttons were pressed
            if self.runs.Robot.hub.buttons.pressed() == Button.LEFT:
                # Goes back by 1 run
                self.current_run -= 1
                # Updates the Display
                self.runs.Robot.hub.display.number(self.current_run)
            elif self.runs.Robot.hub.buttons.pressed() == Button.RIGHT:
                # Goes forward by 1 run
                self.current_run += 1
                # Updates the Display
                self.runs.Robot.hub.display.number(self.current_run)
            elif self.runs.Robot.hub.buttons.pressed() == Button.CENTER:
                self.call_run()
            # Debounce of 10 milliseconds to mitigate double clicks
            wait(10)

    def call_run(self) -> None:
        # Matches the current run and runs it
        match self.current_run:
            case 1:
                self.runs.run1()
            case 2:
                self.runs.run2()
            # Default case if none of the above matched
            case _:
                self.current_run = 1


if __name__ == "__main__":
    master = Master()
    master.main()
