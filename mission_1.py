from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, 
from Setup import hub, robot, right_attachment


def run_mission():
    right_attachment.run_target(target_angle=-10, wait=False, speed=500)
    robot.use_gyro(True)
    robot.straight(670)
    robot.use_gyro(False)
    robot.arc(radius=-100, angle=45)
    # robot.turn(-50)
    # robot.straight(-50) 
    # robot.straight(10)  
    # robot.arc(radius=-70, angle=40)
    # robot.turn(30)
    # robot.turn(-30)
    # robot.straight(-600)  
    # robot.settings(straight_speed=400, straight_acceleration=400)
    # robot.arc(radius=-200, angle=28, then=Stop.COAST)
    # robot.arc(radius=200, angle=28)
    # robot.straight(350)
    # robot.straight(-150)
    # robot.turn(90)
    # right_attachment.run_target(speed=500, target_angle=-220, wait=False)
    # robot.arc(radius=-225, angle=135)
    # robot.straight(70)
    # right_attachment.run_target(speed=500, target_angle=100)
    # robot.settings(straight_speed=600)
    # robot.arc(radius=-400, angle=-110)

run_mission()


