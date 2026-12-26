from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from Setup import hub, robot, right_attachment, left_attachment



def run_mission():
    robot.settings(turn_acceleration=500, straight_acceleration=600, straight_speed=500, turn_rate=500)
    # robot.settings(straight_speed=600, turn_rate=500)
    # right_attachment.run_angle(speed=500, rotation_angle=-200, wait=False)
    robot.arc(radius=-400, angle=30)
    robot.arc(radius=400, angle=30)
    robot.straight(165)
    left_attachment.run_angle(speed=300, rotation_angle=-300, wait=False)   
    robot.arc(radius=290, angle=38)
    #robot.straight(30)
    #right_attachment.run_angle(speed=400, rotation_angle=-200)
    # robot.settings(straight_speed=100)
    robot.straight(120)
    robot.settings(turn_acceleration=500,straight_acceleration=600, straight_speed=500,turn_rate=500)
    left_attachment.run_angle(speed=500, rotation_angle=220, wait=False)
    right_attachment.run_angle(speed=400, rotation_angle=-200)
    left_attachment.run_angle(speed=1000, rotation_angle=-190, wait=False)
    right_attachment.run_angle(speed=1000, rotation_angle=200)
    robot.straight(-0)
    robot.settings(straight_speed=1000, straight_acceleration=500)
    robot.straight(-90)

    robot.arc(radius=-50, angle=-45)

    # left_attachment.run_angle(speed=800, rotation_angle=120, wait=False)
    # robot.turn(20)
    # robot.straight(60)
    # robot.arc(angle=25, radius=60)
    # robot.turn(-5)
    right_attachment.run_angle(speed=1000, rotation_angle=-400, wait=False)
    robot.straight(-450)
    left_attachment.run_angle(speed=200, rotation_angle=-90, wait=False)
    robot.turn(-42)
    right_attachment.run_angle(speed=1000, rotation_angle=400, wait=False)
    robot.settings(straight_speed=100)
    # right_attachment.run_angle(speed=500, rotation_angle=200, wait=False)
    robot.straight(290)

    robot.straight(-5)
    right_attachment.run_angle(speed=1000, rotation_angle=-400)
    robot.settings(turn_acceleration=1000, straight_acceleration=600, straight_speed=500, turn_rate=1000)
    robot.straight(-130)
    robot.turn(-105)
    # robot.settings(straight_speed=700)
    # robot.arc(radius=80, angle=-90)
    robot.straight(-150)
    robot.arc(radius=-600, angle=-72)
    # robot.straight(-180)
    # robot.arc(radius=-200, angle=-20)
    # robot.straight(-130)
    robot.turn(-90)

# run_mission()

