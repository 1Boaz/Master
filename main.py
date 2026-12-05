#!/usr/bin/env pybricks-micropython

from Robot import Robot
from Run import run1


robot = Robot()

run1(robot)
# from pybricks.parameters import Button

# from Robot import Robot
# from Run import run1
# import threading

# runs = [run1]

# def main():
#     robot = Robot()
#     current_run = 0
#     run_running = False
#     run_thread = None

#     while True:
#         pressed = robot.hub.buttons.pressed()
#         if Button.LEFT_UP in pressed:
#             run_running = False

#         if not run_running:
#             if Button.LEFT in pressed:
#                 current_run -= 1
#                 if current_run <= 0:
#                     current_run = len(runs) - 1
#             elif Button.RIGHT in pressed:
#                 current_run += 1
#                 if current_run >= len(runs):
#                     current_run = 0
#             elif Button.CENTER in pressed:
#                 run_running = True
#                 run_thread = threading.Thread(target=runs[current_run])
#                 run_thread.start()

# main()