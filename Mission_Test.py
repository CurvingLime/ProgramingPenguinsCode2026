from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, 
from Setup import hub, robot, right_attachment



def run_mission():
    robot.straight(150)
    # robot.turn(-70)
    while not hub.buttons.pressed():
        wait(10)
    
    pressed = hub.buttons.pressed()


run_mission()




