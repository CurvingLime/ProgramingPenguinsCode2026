from pybricks.pupdevices import Motor
from pybricks.parameters import Port,Direction
from pybricks.robotics import DriveBase

left_motor = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_motor = Motor(Port.B)

robot = DriveBase(left_motor, right_motor, wheel_diameter=62, axle_track=100)

robot.use_gyro(True)

robot.straight(900)

# robot.turn(90)

# robot.straight(300)

# robot.straight(-250)

# robot.turn(-90)

# robot.straight(-250)