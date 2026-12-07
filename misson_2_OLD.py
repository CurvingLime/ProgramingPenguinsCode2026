from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, 
from Setup import hub, robot, right_attachment, left_attachment
def run_mission():
    left_attachment.run_angle(speed=500,rotation_angle=-325,wait=False)
    robot.arc(radius=90,angle=65)
    robot.straight(385)
    robot.straight(-30)
    left_attachment.run_angle(speed=500,rotation_angle=100)
    robot.settings(straight_speed=50)
    robot.straight(-150)
    robot.settings(straight_speed=1000)
    robot.straight(-220)
    robot.arc(radius=90, angle=-64)
    # robot.turn(-10)
# run_mission()



