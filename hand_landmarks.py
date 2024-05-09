import cv2 as cv
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands = 1, # number of hands to detect
    min_detection_confidence = 0.5,
    min_tracking_confidence = 0.5
)
video = cv.VideoCapture(0)

while video.isOpened():
    ret, frame = video.read()
    frame = cv.flip(frame, 1)
    frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)

    result = hands.process(frame)
    frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)

    if not ret:
        break

    if result.multi_hand_landmarks is not None :
        for landmarks in result.multi_hand_landmarks:
            print(result.multi_hand_landmarks)
            mp_drawing.draw_landmarks(frame, landmarks, mp_hands.HAND_CONNECTIONS)

    k = cv.waitKey(1)
    if k == ord('q') :
        break
    cv.imshow('hand', frame)

video.release()
cv.destroyAllWindows()