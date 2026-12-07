from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, 
from Setup import hub, robot, right_attachment, left_motor, right_motor,left_attachment



def run_mission():
    robot.arc(radius=95,angle=90)
    robot.settings(straight_speed=300, turn_rate=400)
    robot.straight(300)
    robot.turn(5)
    robot.straight(290)
    robot.arc(radius=-100,angle=5)
    robot.arc(radius=-110,angle=30)   
    robot.settings(turn_rate=500)
    # robot.straight(20)
    robot.straight(-20)
    robot.use_gyro(False)
    robot.turn(-60)
    robot.settings(turn_rate=300)    
    robot.use_gyro(True)

    robot.turn(50)
    robot.straight(-140)
    robot.turn(-69)
    robot.arc(radius=300, angle=25.5)

    left_attachment.run_angle(rotation_angle=-200, speed=1000)
    robot.settings(straight_speed=500)
    robot.straight(450)
    right_motor.run_angle(rotation_angle=50,speed=500)
    robot.straight(-20)
    left_attachment.run_angle(rotation_angle=170, speed=1000)
    left_attachment.run_angle(rotation_angle=-200, speed=1000)
    left_attachment.run_angle(rotation_angle=205, speed=1000)
    left_attachment.run_angle(rotation_angle=-100, speed=1000, wait=False)
    # robot.settings(straight_speed=150)

    robot.straight(-140)
    # left_attachment.run_angle(rotation_angle=-40, speed=1000)
    # robot.arc(radius=60, angle=65)
    # robot.straight(200)
    # robot.turn(20)
    # robot.straight(300)

    # robot.arc(radius=400, angle=30)
    # robot.arc(radius=150, angle=40)    
    # robot.straight(50)
    # robot.turn(-70)
    # left_attachment.run_angle(rotation_angle=80, speed=500)
    # robot.settings(straight_speed=150)

    # robot.use_gyro(False)
    # robot.straight(200)
    # robot.use_gyro(True)
    # left_attachment.run_angle(rotation_angle=-90, speed=500)
    
    # robot.straight(-35)
    # robot.turn(20)
    # robot.arc(radius=-800, angle=-10)
    # robot.straight(-10)
    # robot.arc(radius=-35, angle=45)
    # robot.straight(210)
    # robot.turn(37)

    # robot.use_gyro(False)
    # robot.straight(180)
    # robot.turn(-40)
    # # robot.straight(30)
    # robot.use_gyro(True)    
    # robot.settings(straight_speed=50)
    # robot.straight(-200)    

    # robot.settings(straight_speed=300)
    # right_attachment.run_angle(rotation_angle=600, speed=-500)
    # robot.turn(34)
    # robot.straight(320)
    # robot.turn(30)
    # robot.straight(800)
                                                                       

    # # robot.straight(-20)
    # # robot.turn(5)
    # # robot.arc(radius=-700, angle=-10) 
    # # robot.arc(radius=100, angle=20)
    # # robot.straight(-50)
    # # robot.turn(-55)
    # # robot.straight(170)
    # # robot.turn(20)
    # # robot.use_gyro(False)
    # # robot.straight(250)
    # # robot.use_gyro(True)
    

    # robot.use_gyro(False)
    # robot.straight(-80)
    # robot.use_gyro(True)
    # robot.arc(radius=-45,angle=50)
    # robot.straight(100)
    # robot.turn(25)
    # robot.straight(200)
    
    # robot.straight(10)
    # robot.straight(-30)
    # robot.settings(turn_rate=400)
    # robot.turn(-40)
    # robot.turn(40)
    # robot.turn(-40)
    # robot.turn(40)    
    # robot.straight(20)
    # robot.arc(radius=-50, angle=-23)
    # robot.straight(-70)
    # robot.arc(radius=-30, angle=-20)
    # robot.straight(-160)
    # robot.arc(radius=-50, angle=70)
    # robot.straight(150)
    # robot.turn(-16)
    # robot.straight(155)
    # robot.straight(-10)
    # robot.use_gyro(False)
    # robot.turn(37)
    # robot.use_gyro(True)
    # robot.turn(-21)
    # robot.straight(-120)
    # # robot.turn(-15)
    # # robot.straight(-50)
    # robot.arc(angle=70, radius=90)
    # robot.settings(straight_speed=150)
    # robot.straight(270)
    # robot.turn(30)
    # robot.settings(straight_speed=300, turn_rate=300)
    # left_attachment.run_angle(rotation_angle=-350, speed=500)
    # robot.arc(angle=50, radius=50)
    # # robot.straight(220)
    # left_attachment.run_angle(rotation_angle=50, speed=500)
    

  

run_mission()

