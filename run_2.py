from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, 
from Setup import hub, robot, right_attachment, left_attachment,



def run_mission():
    print(hub.imu.heading())
    right_attachment.run_angle(rotation_angle=400, speed=700, wait=False)    
    robot.use_gyro(True)
    robot.straight(620)
    robot.turn(90)
    print(hub.imu.heading())
    robot.straight(278)
    robot.turn(-90)
    left_attachment.run_angle(rotation_angle=-300, speed=400, wait=False)
    robot.settings(straight_speed=400)
    robot.straight(230)
    right_attachment.run_angle(rotation_angle=-150, speed=800)
    left_attachment.run_angle(rotation_angle=175, speed=200)
    print(hub.imu.heading())
    # robot.use_gyro(False)
    # robot.turn(-10)
    # robot.use_gyro(True)
    robot.straight(-80)
    # right_attachment.run_angle(rotation_angle=300, speed=800, wait=False)
    # robot.straight(170)
    # robot.use_gyro(False)
    # robot.turn(10)
    # robot.use_gyro(True)

    robot.settings(straight_speed=40)
    robot.straight(-25)
    robot.settings(straight_speed=200)
    robot.straight(-125)
    robot.settings(straight_speed=1000)
    robot.turn(45)
    right_attachment.run_angle(rotation_angle=-250, speed=500, wait=False)
    robot.straight(-520)
    robot.turn(-45)
    robot.straight(-250)

# run_mission()