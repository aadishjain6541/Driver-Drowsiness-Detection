"""
Driver Drowsiness Detection System
A beginner-friendly computer vision project using OpenCV and MediaPipe.
Run this program while seated safely and test with the webcam. It is a
demonstration project, not a certified vehicle safety device.
"""

import time
import cv2
import mediapipe as mp
import numpy as np
import pygame

# -------------------- SETTINGS --------------------
EAR_THRESHOLD = 0.21       # Lower value means eyes are more closed
CLOSED_FRAMES_LIMIT = 18   # At ~30 FPS, about 0.6 seconds
CAMERA_INDEX = 0

# MediaPipe Face Mesh eye landmark indexes
LEFT_EYE = [362, 385, 387, 263, 373, 380]
RIGHT_EYE = [33, 160, 158, 133, 153, 144]


def eye_aspect_ratio(landmarks, eye_indices, width, height):
    """Calculate Eye Aspect Ratio (EAR) from six eye landmarks."""
    points = []
    for index in eye_indices:
        landmark = landmarks[index]
        points.append(np.array([landmark.x * width, landmark.y * height]))

    # Vertical eye distances
    vertical_1 = np.linalg.norm(points[1] - points[5])
    vertical_2 = np.linalg.norm(points[2] - points[4])

    # Horizontal eye distance
    horizontal = np.linalg.norm(points[0] - points[3])

    if horizontal == 0:
        return 0.0

    return (vertical_1 + vertical_2) / (2.0 * horizontal)


def start_alarm():
    """Start a repeating warning tone."""
    if not pygame.mixer.get_init():
        pygame.mixer.init()
    sample_rate = 22050
    duration = 0.35
    frequency = 850
    samples = np.arange(int(sample_rate * duration))
    wave = 0.25 * np.sin(2 * np.pi * frequency * samples / sample_rate)
    audio = (wave * 32767).astype(np.int16)
    sound = pygame.sndarray.make_sound(audio)
    sound.play(-1)
    return sound


def main():
    camera = cv2.VideoCapture(CAMERA_INDEX)
    if not camera.isOpened():
        print("Error: Webcam not found. Check your camera connection.")
        return

    mp_face_mesh = mp.solutions.face_mesh
    closed_frames = 0
    alarm_sound = None
    alarm_active = False

    print("Driver Drowsiness Detection started.")
    print("Press 'q' to quit.")

    try:
        with mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        ) as face_mesh:

            while True:
                success, frame = camera.read()
                if not success:
                    print("Could not read from webcam.")
                    break

                frame = cv2.flip(frame, 1)
                height, width = frame.shape[:2]
                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                results = face_mesh.process(rgb_frame)

                status = "Face not detected"
                color = (0, 165, 255)

                if results.multi_face_landmarks:
                    face_landmarks = results.multi_face_landmarks[0].landmark

                    left_ear = eye_aspect_ratio(face_landmarks, LEFT_EYE, width, height)
                    right_ear = eye_aspect_ratio(face_landmarks, RIGHT_EYE, width, height)
                    ear = (left_ear + right_ear) / 2.0

                    if ear < EAR_THRESHOLD:
                        closed_frames += 1
                        status = "Eyes closed"
                        color = (0, 165, 255)
                    else:
                        closed_frames = 0
                        status = "Driver alert"
                        color = (0, 200, 0)

                    if closed_frames >= CLOSED_FRAMES_LIMIT:
                        status = "WARNING: DROWSINESS DETECTED!"
                        color = (0, 0, 255)

                        if not alarm_active:
                            alarm_sound = start_alarm()
                            alarm_active = True
                    elif alarm_active:
                        if alarm_sound is not None:
                            alarm_sound.stop()
                        alarm_active = False
                        alarm_sound = None

                    cv2.putText(
                        frame, f"EAR: {ear:.2f}", (20, 80),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2
                    )

                else:
                    # Do not keep an old alarm running if the face disappears.
                    closed_frames = 0
                    if alarm_active and alarm_sound is not None:
                        alarm_sound.stop()
                    alarm_active = False
                    alarm_sound = None

                cv2.putText(
                    frame, status, (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2
                )
                cv2.putText(
                    frame, "Press Q to quit", (20, height - 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1
                )

                cv2.imshow("Driver Drowsiness Detection", frame)

                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break

    finally:
        if alarm_sound is not None:
            alarm_sound.stop()
        camera.release()
        cv2.destroyAllWindows()
        pygame.quit()
        print("System stopped.")


if __name__ == "__main__":
    main()
