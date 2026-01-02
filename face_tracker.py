"""Face tracking application for Reachy Mini using Haar Cascades.

This script detects the largest face in the camera view and moves 
Reachy's head to center it using `look_at_image`.
Includes exponential moving average (EMA) smoothing to reduce jitter.

Commands:
    'q': Quit
"""

import cv2
import time
import numpy as np
from reachy_mini import ReachyMini
from reachy_mini.utils import create_head_pose

def main():
    # Load parameters
    cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(cascade_path)
    
    # Smoothing factor for detected face position (Noise reduction)
    ALPHA = 0.5
    
    # Gain factor for movement (Damping)
    # 1.0 = Try to center face immediately (Prone to overshoot with latency)
    # 0.5 = Move 50% towards the face (Balanced)
    GAIN = 0.5

    # Current smoothed face position
    current_face_x, current_face_y = None, None
    
    if face_cascade.empty():
        print(f"Error: Could not load classifier from {cascade_path}")
        return

    print("Opening Reachy Mini camera for face tracking...")
    print("Press 'q' to quit.")

    with ReachyMini() as mini:
        # Initialize head position to neutral (0,0,0)
        print("Resetting head position...")
        mini.goto_target(
            create_head_pose(x=0, y=0, z=0, roll=0, pitch=0, yaw=0),
            duration=2.0
        )
        time.sleep(1.0) # Wait for movement to complete


        try:
            while True:
                frame = mini.media.get_frame()
                if frame is None:
                    continue

                # Get original dimensions
                orig_h, orig_w = frame.shape[:2]
                center_screen_x = orig_w / 2
                center_screen_y = orig_h / 2

                # Optimize: Resize frame for faster detection
                scale_percent = 50 
                width = int(orig_w * scale_percent / 100)
                height = int(orig_h * scale_percent / 100)
                small_frame = cv2.resize(frame, (width, height))
                
                gray = cv2.cvtColor(small_frame, cv2.COLOR_BGR2GRAY)

                faces = face_cascade.detectMultiScale(
                    gray,
                    scaleFactor=1.1,
                    minNeighbors=5,
                    minSize=(30, 30)
                )

                if len(faces) > 0:
                    # Find the largest face
                    target_face = max(faces, key=lambda f: f[2] * f[3])
                    x_s, y_s, w_s, h_s = target_face
                    
                    # Convert coordinates back to original frame scale
                    scale_factor = 100 / scale_percent
                    x = int(x_s * scale_factor)
                    y = int(y_s * scale_factor)
                    w = int(w_s * scale_factor)
                    h = int(h_s * scale_factor)
                    
                    # Calculate center of the detected face
                    face_cx = x + w / 2
                    face_cy = y + h / 2

                    # Apply smoothing to the detection (Noise filter)
                    if current_face_x is None:
                        current_face_x, current_face_y = face_cx, face_cy
                    else:
                        current_face_x = ALPHA * face_cx + (1 - ALPHA) * current_face_x
                        current_face_y = ALPHA * face_cy + (1 - ALPHA) * current_face_y

                    # Calculate Error (Distance from screen center)
                    error_x = current_face_x - center_screen_x
                    error_y = current_face_y - center_screen_y
                    
                    # Apply GAIN to the error (Damping)
                    # Instead of looking directly at the face, we look at a point "GAIN" amount towards it.
                    # This compensates for system latency and prevents overshoot.
                    # target_u, v is the pixel coordinate we want the robot to CENTER on.
                    # We want to shift the center by (error * GAIN).
                    target_u = center_screen_x + (error_x * GAIN)
                    target_v = center_screen_y + (error_y * GAIN)
                    
                    mini.look_at_image(target_u, target_v, duration=0.2)

                    # Visualization
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    
                    # Draw smoothed face center
                    cv2.circle(frame, (int(current_face_x), int(current_face_y)), 5, (0, 0, 255), -1) 
                    
                    # Draw target point (where we are telling the robot to look)
                    cv2.circle(frame, (int(target_u), int(target_v)), 5, (0, 255, 255), -1) # Yellow
                    
                    # Draw crosshair
                    cv2.line(frame, (int(center_screen_x), 0), (int(center_screen_x), orig_h), (200, 200, 200), 1)
                    cv2.line(frame, (0, int(center_screen_y)), (orig_w, int(center_screen_y)), (200, 200, 200), 1)

                    debug_text = f"Err: {int(error_x)},{int(error_y)} Gain: {GAIN}"
                    cv2.putText(frame, debug_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                    
                else:
                    cv2.putText(frame, "Searching...", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)

                cv2.imshow('Face Tracking', frame)

                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break

        except KeyboardInterrupt:
            print("Interrupted by user.")
        finally:
            cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
