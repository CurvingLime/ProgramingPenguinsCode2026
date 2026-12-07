from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, 
from Setup import hub, robot, right_attachment, left_motor, right_motor,left_attachment



def run_mission():
    robot.settings(turn_acceleration=300, turn_rate=300)
    robot.arc(radius=30,angle=90)
    robot.settings(straight_speed=300, turn_rate=500)
    robot.straight(645)
    # robot.turn(-5)
    # robot.straight(330)
    robot.arc(radius=-100,angle=10)
    robot.arc(radius=-270,angle=22)   
    robot.settings(turn_rate=500)
    # robot.straight(20)
    robot.use_gyro(False)
    print("1")
    robot.straight(-50)
    print("1.5")
    robot.turn(-45)
    print("2")
    robot.settings(turn_rate=300)    
    robot.use_gyro(True)
    print("3")

    right_attachment.run_angle(rotation_angle=-200, speed=500, wait=False)
    # robot.straight(-30)
    # robot.turn(50)
    robot.arc(radius=-50, angle=-70)
    # robot.arc(radius=-50, angle=-40)
    robot.straight(-250)
    robot.arc(radius=-50, angle=100)
    robot.arc(radius=235, angle=91)
    robot.straight(70)

    left_attachment.run_angle(rotation_angle=410, speed=520)
    left_attachment.run_angle(rotation_angle=-410, speed=500, wait=False)
    right_attachment.run_angle(rotation_angle=200, speed=200, wait=False)
    robot.straight(210)
    robot.arc(radius=250, angle=30)   
    # robot.straight(40)
    robot.settings(straight_acceleration=1000, straight_speed=1000, turn_acceleration=1000, turn_rate=1000)
    right_attachment.run_angle(rotation_angle=-140, speed=400)
    robot.arc(radius=-960, angle=28)
    robot.turn(-95)
    robot.straight(-140)

    
# run_mission()

