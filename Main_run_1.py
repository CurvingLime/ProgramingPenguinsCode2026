from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from Setup import hub, robot, right_attachment, left_attachment

def run_mission():
    right_attachment.run_angle(speed=600, rotation_angle=600, wait=False)
    robot.settings(turn_acceleration=400, straight_acceleration=400, straight_speed=400)
    robot.straight(700)
    robot.arc(radius=-140, angle=22)
    robot.arc(radius=140, angle=22)
    #We extent the roots here
    right_attachment.run_angle(speed=1000, rotation_angle=-600)
    robot.straight(115) 
    #we are in posision here
    left_attachment.run_angle(speed=600, rotation_angle=-400)
    #wait for team to see cadidid
    wait(2000)
    left_attachment.run_angle(speed=300, rotation_angle=200)
    left_attachment.run_angle(speed=500, rotation_angle=200, wait=False) 
    # finishes and goses back
    robot.settings(straight_speed=700)
    robot.straight(-925)

  
# run_mission()