from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

left_motor = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_motor = Motor(Port.B)
right_attachment = Motor(Port.D)
left_attachment = Motor(Port.C)
if(hub.system.name() == "Ruby"):
    robot = DriveBase(left_motor, right_motor, wheel_diameter=62.4, axle_track=118)
else:    
    robot = DriveBase(left_motor, right_motor, wheel_diameter=56, axle_track=114)
robot.use_gyro(True)
