from reachy_mini import ReachyMini
import time

print("Connecting to Reachy Mini...")
# Connect to the running daemon
with ReachyMini() as mini:
    print("Connected to Reachy Mini!")
    
    # Wiggle antennas
    print("Wiggling antennas...")
    mini.goto_target(antennas=[0.5, -0.5], duration=1.0)
    time.sleep(1.0)
    
    mini.goto_target(antennas=[-0.5, 0.5], duration=1.0)
    time.sleep(1.0)
    
    mini.goto_target(antennas=[0, 0], duration=1.0)
    time.sleep(1.0)

    print("Done!")
