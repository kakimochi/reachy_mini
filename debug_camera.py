from cv2_enumerate_cameras import enumerate_cameras
import cv2

print("Enumerating cameras...")
try:
    for c in enumerate_cameras(cv2.CAP_V4L2):
        print(f"Index: {c.index}, Name: {c.name}, VID: {c.vid}, PID: {c.pid}, Path: {c.path}")
except Exception as e:
    print(f"Error enumerating cameras: {e}")
