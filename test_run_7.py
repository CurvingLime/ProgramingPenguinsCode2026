from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch 
from Setup import hub, right_attachment, left_attachment, robot

def run_mission():
    robot.settings(straight_speed=400, straight_acceleration=400, turn_rate=400, turn_acceleration=400)
    right_attachment.run_angle(speed=200, rotation_angle=-150)
    robot.arc(radius=300, angle=-90)
run_mission()


