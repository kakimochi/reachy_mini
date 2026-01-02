from reachy_mini import ReachyMini 
from reachy_mini.utils import create_head_pose
import numpy as np

def init_pose(mini):
    mini.goto_target(
        head=create_head_pose(z=0, mm=True),
        antennas=np.deg2rad([0, 0]),
        body_yaw=np.deg2rad(0),
        duration=2.0,
        method='minjerk'
    )

def pose_a(mini):
    mini.goto_target(
        head=create_head_pose(z=10, mm=True),
        antennas=np.deg2rad([45, 45]),
        body_yaw=np.deg2rad(30),
        duration=2.0,
        method='minjerk'
    )

def main():
    with ReachyMini() as mini:
        init_pose(mini)
        pose_a(mini)
        init_pose(mini)

if __name__ == '__main__':
    main()
