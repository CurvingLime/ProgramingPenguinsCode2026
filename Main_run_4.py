from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, 
from Setup import hub, robot, right_attachment, left_attachment

def run_mission():
    robot.settings(turn_acceleration=400, straight_acceleration=400, straight_speed=400)
    left_attachment.run_angle(speed=500,rotation_angle=-490, wait=False)
    robot.arc(angle=45, radius=70)
    robot.straight(405)
    robot.straight(-28)
 
    left_attachment.run_angle(speed=560,rotation_angle=110)
    robot.settings(straight_speed=150)
    robot.straight(-50)
    left_attachment.run_angle(speed=560,rotation_angle=50)    

    robot.settings(turn_acceleration=1000, straight_acceleration=1000, straight_speed=1000)
    robot.straight(-50)
    robot.turn(50)
    robot.arc(angle=-87, radius=300)
    # robot.arc(angle=-30, radius=100)


# run_mission()



