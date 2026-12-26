from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from Setup import hub, robot, right_attachment, left_attachment


def run_mission():
    robot.settings(turn_acceleration=400, straight_acceleration=400, straight_speed=400)
    # right_attachment.run_angle(rotation_angle=400, speed=700, wait=False)
    robot.use_gyro(True)
    robot.straight(170)
    left_attachment.run_angle(rotation_angle=-150, speed=1000, wait=False)
    robot.turn(45)
    robot.straight(452)
    left_attachment.run_angle(rotation_angle=-250, speed=200, wait=False)
    robot.turn(-45)

    robot.settings(
        turn_acceleration=400,
        straight_acceleration=1000,
        straight_speed=1000
    )
    robot.straight(320)
    robot.settings(turn_acceleration=400, straight_acceleration=400, straight_speed=400)
    # robot.straight(-10)
    right_attachment.run_angle(rotation_angle=-180, speed=800, wait=False)
    left_attachment.run_angle(rotation_angle=200, speed=220)

    # robot.straight(-80)
    # robot.turn(-18)
    # robot.turn(18)
    robot.settings(straight_speed=50)
    robot.straight(-40)
    robot.turn(25)
    robot.settings(straight_speed=200)
    robot.straight(-170)
    robot.settings(
        turn_acceleration=1000,
        straight_acceleration=1000,
        straight_speed=1000
    )
    robot.turn(20)
    right_attachment.run_angle(rotation_angle=-250, speed=500, wait=False)
    robot.straight(-510)
    robot.turn(-40)
    robot.straight(-250)


run_mission()

