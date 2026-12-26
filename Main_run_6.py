from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from Setup import hub, right_attachment, left_attachment, robot

def run_mission():
    robot.settings(turn_acceleration=500, straight_acceleration=600, straight_speed=500, turn_rate=500)
    right_attachment.run_angle(rotation_angle=-200, speed=500, wait=False)
    robot.arc(radius=100,angle=72)
    robot.straight(670)
    robot.arc(radius=280, angle=18)

    left_attachment.run_angle(speed=500, rotation_angle=500)
    left_attachment.run_angle(speed=1000, rotation_angle=-200)
    left_attachment.run_angle(speed=1000, rotation_angle=-300, wait=False)
    robot.straight(50)
    right_attachment.run_angle(rotation_angle=200, speed=100, wait=False)
    robot.straight(160)
    robot.arc(radius=250, angle=30)   
    # robot.straight(40)
    
    robot.settings(straight_acceleration=1000, straight_speed=1000, turn_acceleration=1000, turn_rate=1000)
    right_attachment.run_angle(rotation_angle=-140, speed=400)
    robot.arc(radius=-960, angle=28)
    robot.turn(-95)
    robot.straight(-140)


# run_mission()


