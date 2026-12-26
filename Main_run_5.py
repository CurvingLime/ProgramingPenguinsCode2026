from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from Setup import hub, robot, right_attachment, left_motor, right_motor,left_attachment



def run_mission():
    
    robot.settings(turn_acceleration=300, turn_rate=300)
    robot.arc(radius=30,angle=90)
    robot.settings(straight_speed=300, turn_rate=500)
    robot.straight(645)

    robot.arc(radius=-100,angle=10)
    robot.arc(radius=-400,angle=18)
    robot.settings(turn_rate=500)
    robot.use_gyro(False)
    robot.straight(-50)
    robot.turn(-45)
    robot.settings(turn_rate=300)    
    robot.use_gyro(True)

    robot.turn(65)
    # robot.arc(radius=1, angle=-50)
    robot.settings(straight_acceleration=1000, straight_speed=1000, turn_acceleration=1000, turn_rate=1000)
    robot.straight(-660)
    robot.arc(radius=100,angle=-95)


    
# run_mission()

