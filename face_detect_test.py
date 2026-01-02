"""Face detection test script for Reachy Mini using Haar Cascades.

This script captures video from Reachy Mini's camera, detects faces,
and draws rectangles around them. It does NOT move the robot.
"""

import cv2
import time
from reachy_mini import ReachyMini

def main():
    # Load the pre-trained Haar Cascade classifier for frontal face
    cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(cascade_path)

    if face_cascade.empty():
        print(f"Error: Could not load classifier from {cascade_path}")
        return

    print("Opening Reachy Mini camera for face detection test...")
    print("Press 'q' to quit.")

    # Initialize Reachy Mini to get access to the camera
    # We don't strictly need motor control here, but ReachyMini handles camera init convenienty
    with ReachyMini() as mini:
        try:
            while True:
                # Get the latest frame
                frame = mini.media.get_frame()
                if frame is None:
                    continue

                # Convert to grayscale for detection (Haar cascades work on grayscale)
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

                # Detect faces
                # scaleFactor=1.1: Image size is reduced by 10% at each image scale
                # minNeighbors=5: How many neighbors each candidate rectangle should have to retain it
                faces = face_cascade.detectMultiScale(
                    gray,
                    scaleFactor=1.1,
                    minNeighbors=5,
                    minSize=(30, 30)
                )

                # Draw rectangles around the faces
                for (x, y, w, h) in faces:
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                    
                    # Display debug info
                    cv2.putText(frame, f"Face: {x},{y}", (x, y-10), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)

                # Display the resulting frame
                cv2.imshow('Face Detection Test', frame)

                # Exit loop on 'q' press
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
        
        except KeyboardInterrupt:
            print("Interrupted by user.")
        finally:
            cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
