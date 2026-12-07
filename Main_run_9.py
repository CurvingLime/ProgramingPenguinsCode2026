from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, 
from Setup import hub, right_attachment, left_attachment, robot

def run_mission():
    robot.settings(straight_speed=600, straight_acceleration=600)
    robot.straight(380)
    robot.straight(-20)
    robot.use_gyro(False)
    right_attachment.run_angle(rotation_angle=170, speed=200)
    right_attachment.run_angle(rotation_angle=-100, speed=500)
    right_attachment.run_angle(rotation_angle=100, speed=500)
    robot.settings(straight_speed=1000, straight_acceleration=1000)

    for i in range(5):
        robot.straight(-70)
        robot.straight(80)

    robot.turn(30)
    robot.straight(30)
    for i in range(3):
        robot.turn(-60)
        robot.turn(60)
    
   
# run_mission()
