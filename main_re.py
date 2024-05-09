import mediapipe as mp
import cv2 as cv
import random
import datetime
from path import model_path

mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    max_num_hands = 1, # number of hands to detect
    min_detection_confidence = 0.5,
    min_tracking_confidence = 0.5
)

# set options for gesture recognizer model
BaseOptions = mp.tasks.BaseOptions
GestureRecognizer = mp.tasks.vision.GestureRecognizer
GestureRecognizerOptions = mp.tasks.vision.GestureRecognizerOptions
GestureRecognizerResult = mp.tasks.vision.GestureRecognizerResult
VisionRunningMode = mp.tasks.vision.RunningMode

# set options for showing text
position = (50, 50)
delay = 1000 # use milliseconds

# callback function for GestureRecognizer
def on_recognized(result, image, timestamp):
    if result == "rock" or "paper" or "scissors":
        return result, timestamp
    
    else:
        return None
    
options = GestureRecognizerOptions(
    base_options = BaseOptions(model_asset_path = model_path)
    running_mode = VisionRunningMode.LIVE_STREAM,
    result_callback = on_recognized
)

def display_text(frame, init_time, position):
    current_time = datetime.now()
    elapsed_time = datetime.time() - init_time

    text = [
        "Prepare Rock/Scissor/Paper in 3 seconds",
        "Show your hand on the camera",
        "3",
        "2",
        "1",
    ]
    for i in range(len(text)):
        if gesture:
            last_detected = datetime.now()
        else:
            if (datetime.now() - last_detected).total_seconds() < 2:
                cv.putText(frame, text[i], position, cv.FONT_ITALIC, fontScale=1, color=(0, 0, 255), thickness=2)
            
# start video capturing
cap = cv.VideoCapture(0)

init_time = datetime.now()
while cap.isOpened():
    ret, frame = cap.read()
    frame = cv.flip(frame, 1)

    if not ret:
        break

    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)

    with GestureRecognizer.create_from_options(options) as recognizer:
        recognizer.recognize_async(mp_image, mp.Timestamp.from_seconds(datetime.time()).value)
    gesture = GestureRecognizerResult

    

    
