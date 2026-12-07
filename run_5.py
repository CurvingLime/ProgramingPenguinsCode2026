from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, 
from Setup import hub, robot, right_attachment, left_motor, right_motor,left_attachment



def run_mission():
    robot.settings(turn_acceleration=400, straight_acceleration=400, straight_speed=450)
    robot.arc(radius=130, angle=65)
    robot.straight(450)
    robot.arc(radius=120, angle=25)
    left_attachment.run_until_stalled(speed=-1000, then=Stop.HOLD, duty_limit=35)
    robot.settings(straight_speed=300)
    robot.straight(140)
    robot.straight(-20)
    robot.straight(50)
    robot.straight(-70)
    left_attachment.run_angle(speed=500, rotation_angle=400)
    robot.turn(-6)
    robot.settings(straight_speed=100)
    robot.straight(150)
    robot.settings(turn_acceleration=400, straight_acceleration=400, straight_speed=400)
    robot.arc(radius=60, angle=52)
    robot.straight(130)
    left_attachment.run_angle(speed=500, rotation_angle=-400)    
    robot.straight(-40)
    left_attachment.run_angle(speed=500, rotation_angle=320)  
    robot.turn(-30)
    robot.straight(650)
    robot.turn(-90)
    left_attachment.run_angle(speed=500, rotation_angle=150, wait=False)  
    robot.straight(-50)
    robot.turn(-10)
    robot.straight(-60)
    # robot.straight(600)
    # robot.turn(-125)
    # robot.straight(-50)
  

# run_mission()

