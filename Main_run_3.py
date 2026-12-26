from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from Setup import hub, robot, right_attachment

 

def run_mission():
    robot.use_gyro(True)
    robot.settings(straight_speed=600, straight_acceleration=600)
    # robot.arc(radius=-235, angle=41, then=Stop.COAST)
    # robot.arc(radius=230, angle=41.5)
    # robot.straight(300)
    robot.straight(450)

    robot.settings(straight_speed=400, straight_acceleration=400, turn_rate=400, turn_acceleration=400)
    robot.straight(-140)
    robot.turn(90)
    # right_attachment.run_angle(speed=500, rotation_angle=-330, wait=False)
    robot.arc(radius=-256, angle=135)
    robot.straight(260)
    right_attachment.run_angle(speed=500, rotation_angle=400)
    right_attachment.run_angle(speed=500, rotation_angle=600, wait=False)

    robot.settings(straight_speed=600, straight_acceleration=700)
    robot.arc(radius=-380, angle=-80)
    robot.turn(-34)
    robot.straight(-355)

# run_mission()



