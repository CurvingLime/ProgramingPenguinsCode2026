from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
import Main_run_1, Main_run_2, Main_run_3, Main_run_4, Main_run_5, Main_run_6, Main_run_7, Main_run_8, Main_run_9
from Setup import hub, robot, right_attachment, left_attachment



hub.system.set_stop_button(Button.BLUETOOTH)
Missions = [
    Main_run_1.run_mission,
    Main_run_2.run_mission,
    Main_run_3.run_mission,
    Main_run_4.run_mission,
    Main_run_5.run_mission,
    Main_run_6.run_mission,
    Main_run_7.run_mission,
    Main_run_8.run_mission,
    Main_run_9.run_mission
]

watch = StopWatch()
last_end = 0
results = []

def sec(ms):
    return "{:.1f}s".format(ms / 1000)


def print_results():
    total_mission_time = 0
    total_transition_time = 0
    print("=" * 32)
    print("Run Summary - ")
    print("{:<12}{:>10}{:>10}".format("Run", "Transition", "Time"))
    for run, transition, duration in results:
        print("{:<12}{:>10}{:>10}".format(run, sec(transition), sec(duration)))
        total_mission_time = total_mission_time + duration
        total_transition_time = total_transition_time + transition
    print("*" * 32) 
    print("Mission time:     " + sec(total_mission_time))   
    print("transition time:  " + sec(total_transition_time))   
    print("Total time:       " + sec(total_mission_time + total_transition_time)) 
    print("=" * 32)        

selected = 0

default_settings = robot.settings

# print (selected)
while True: 
    hub.display.number(selected + 1)
    # print(selected)
    while not hub.buttons.pressed():
        wait(10)
    
    pressed = hub.buttons.pressed()

    if Button.LEFT in pressed:
        selected = (selected - 1) % len(Missions)
        # print(selected)
    elif Button.RIGHT in pressed:
        selected = (selected + 1) % len(Missions)
        # print(selected)
    elif Button.CENTER in pressed:
        while Button.CENTER in hub.buttons.pressed():
            wait(10)

            start = watch.time()
            if last_end == 0:
                transition = 0
            else:
                transition = start - last_end

            robot.reset()
            hub.imu.reset_heading(0)
            # Run the mission
            # robot.settings(*default_settings)
            robot.use_gyro(True)
            hub.system.set_stop_button(Button.LEFT)
            Missions[selected]() 
            hub.system.set_stop_button(Button.BLUETOOTH)
            

            robot.stop()
            left_attachment.stop()
            right_attachment.stop()

            end = watch.time()
            duration = end - start
            last_end = end
            

            results.append((selected + 1, transition, duration))
            print_results()
            if selected ==len(Missions) - 1:
                # print_results()
                results = []
                last_end = 0
            # print_results()
            selected = (selected + 1) % len(Missions)
            
    
    while hub.buttons.pressed():
        wait(10)
    wait(100)