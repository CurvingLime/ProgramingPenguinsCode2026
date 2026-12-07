from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, 
from Setup import hub, robot, right_attachment, left_motor, right_motor,left_attachment



def run_mission():
    robot.arc(radius=35,angle=92)

    robot.settings(straight_speed=300, turn_rate=400)
    robot.straight(270)
    robot.turn(5)
    robot.straight(290)
    robot.arc(radius=-400,angle=5)
    robot.arc(radius=-180,angle=30)   
    robot.settings(turn_rate=500)
    robot.straight(20)
    robot.straight(-30)
    robot.use_gyro(False)
    robot.turn(-50)
    robot.settings(turn_rate=300)    
    robot.use_gyro(True)

    robot.turn(30)
    robot.arc(radius=-80,angle=-30)
    robot.straight(-100)
    robot.turn(-75)
    robot.straight(160)
    robot.turn(-27)
    print(hub.imu.heading())
    robot.straight(130)
    robot.use_gyro(False)
    robot.arc(radius=100,angle=60)    
    robot.use_gyro(True)


    robot.turn(-25)
    robot.straight(-170)
    print(hub.imu.heading())
    robot.arc(radius=100, angle=100)
    robot.settings(straight_speed=100)
    robot.straight(300)
    # robot.arc(radius=70, angle=20)
    robot.settings(straight_speed=300)
    left_attachment.run_angle(rotation_angle=-400, speed=1000, wait=False)
    robot.arc(radius=50,angle=50)  
    robot.straight(130)
    left_attachment.run_angle(rotation_angle=150, speed=1000)    
    robot.arc(radius=90,angle=-30)  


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
                                                                    
  

run_mission()

