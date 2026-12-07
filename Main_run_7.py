from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, 
from Setup import hub, robot, right_attachment, left_attachment,

def run_mission():
    robot.settings(turn_acceleration=600, straight_acceleration=600, straight_speed=400, turn_rate=400)
    robot.straight(200)
    right_attachment.run_angle(rotation_angle=180, speed=120, wait=False)
    robot.arc(radius=450, angle=10)
    # robot.arc(radius=-450, angle=10)
    robot.straight(195)


    left_attachment.run_angle(rotation_angle=90, speed=200, wait=False)
    right_attachment.run_angle(rotation_angle=-70, speed=500)
    robot.settings(turn_acceleration=300, turn_rate=300, straight_acceleration=300, straight_speed=300)
    robot.straight(-110)
    # right_attachment.run_angle(rotation_angle=30, speed=50, wait=False)
    right_attachment.run_angle(rotation_angle=40, speed=50, wait=False)
    robot.turn(25)
    robot.straight(-40)
    # robot.straight(10)
    # right_attachment.run_angle(rotation_angle=70, speed=100, wait=False)   
    robot.arc(radius=50, angle=-25)
    right_attachment.run_angle(rotation_angle=30, speed=130)
    robot.straight(-40)
    robot.settings(straight_speed=1000, straight_acceleration=1000)
    robot.use_gyro(False)
    robot.straight(-300)

# run_mission() 