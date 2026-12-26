from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from Setup import hub, right_attachment, left_attachment, robot

def run_mission():
    robot.settings(straight_acceleration=1000, straight_speed=800)
    robot.straight(250)
    robot.settings(straight_acceleration=100, straight_speed=100)
    robot.straight(-100)
    robot.turn(25)
    robot.straight(-200)

    # right_attachment.run_angle(speed=100, rotation_angle=-140)
    # robot.settings(straight_acceleration=1000, straight_speed=1000)
    # robot.straight(-150)
    # right_attachment.run_angle(speed=100, rotation_angle=-40)
    # robot.straight(-1000)

run_mission()
# The main program starts here.
# print('Hello, Pybricks!')

