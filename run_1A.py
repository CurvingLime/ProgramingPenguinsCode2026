from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, 
from Setup import hub, robot, right_attachment, left_attachment

def run_mission():
    robot.settings(turn_acceleration=400, straight_acceleration=400, straight_speed=400)
    robot.straight(700)
    robot.arc(radius=-140, angle=22)
    robot.arc(radius=140, angle=22)
    robot.straight(130)
    left_attachment.run_angle(speed=500, rotation_angle=-400)
    wait(2000)
    left_attachment.run_angle(speed=500, rotation_angle=150)
    left_attachment.run_angle(speed=500, rotation_angle=250, wait=False)    
    robot.settings(straight_speed=700)
    robot.straight(-925)

  
# run_mission()