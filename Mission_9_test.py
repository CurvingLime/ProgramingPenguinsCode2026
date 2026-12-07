from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, 
from Setup import hub, robot, right_attachment

def run_mission():
    robot.straight(150)
    right_attachment.run_angle(rotation_angle=-300, speed=500)
    right_attachment.run_angle(rotation_angle=-200, speed=100, wait=False)
    robot.straight(-90)
    right_attachment.run_angle(rotation_angle=200, speed=500)
    robot.straight(140)
    # robot.use_gyro(True)
    # robot.settings(straight_speed=400, straight_acceleration=400)
    # robot.arc(radius=-200, angle=28, then=Stop.COAST)
    # robot.arc(radius=200, angle=28)
    # robot.straight(350)
    # robot.straight(-150)
    # robot.turn(90)
    # right_attachment.run_target(speed=500, target_angle=-210, wait=False)
    # robot.arc(radius=-225, angle=135)
    # robot.straight(90)
    # right_attachment.run_target(speed=500, target_angle=100)
    # robot.settings(straight_speed=600)
    # robot.arc(radius=-400, angle=-110)

run_mission()



