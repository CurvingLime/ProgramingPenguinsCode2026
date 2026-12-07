from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, 
from Setup import hub, robot, right_attachment, left_attachment



def run_mission():
    robot.settings(turn_acceleration=400, straight_acceleration=400, straight_speed=400)
    # robot.settings(straight_speed=600, turn_rate=500)
    right_attachment.run_target(speed=500, target_angle=-200, wait=False)
    robot.arc(radius=-400, angle=30)
    robot.arc(radius=400, angle=30)
    robot.straight(100)
    robot.arc(radius=300, angle=45)
    robot.straight(70)
    left_attachment.run_angle(rotation_angle=640, speed=800)
    left_attachment.run_angle(rotation_angle=-200, speed=800)    
    left_attachment.run_angle(rotation_angle=-400, speed=800, wait=False)   
    robot.straight(10)     
    robot.turn(37)
    # misson 11 ends
    robot.straight(-570)
    robot.turn(-37)
    robot.settings(straight_speed=100)
    right_attachment.run_target(speed=500, target_angle=200, wait=False)
    robot.straight(230)
    right_attachment.run_target(speed=800, target_angle=-200)
    robot.settings(straight_speed=700)
    robot.arc(radius=80, angle=-90)
    robot.straight(-370)
    robot.arc(radius=-200, angle=-45)
    robot.straight(-320)
    robot.turn(-90)

# run_mission()

