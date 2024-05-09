import mediapipe as mp
import cv2 as cv
# from recognize import Recognizer as model # customized gesture recognizer
# from result import draw_result()
import random
import time
from path import model_path

position = (50, 50)
delay = 1000
mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    max_num_hands = 1, # number of hands to detect
    min_detection_confidence = 0.5,
    min_tracking_confidence = 0.5
)

model_path = model_path

BaseOptions = mp.tasks.BaseOptions
GestureRecognizer = mp.tasks.vision.GestureRecognizer
GestureRecognizerOptions = mp.tasks.vision.GestureRecognizerOptions
GestureRecognizerResult = mp.tasks.vision.GestureRecognizerResult
VisionRunningMode = mp.tasks.vision.RunningMode

def on_recognized(result, image, timestamp):
    if result == "rock" or "paper" or "scissors":
        return result, timestamp
    else:
        return None

options = GestureRecognizerOptions(
    base_options=BaseOptions(model_asset_path=model_path),
    running_mode=VisionRunningMode.LIVE_STREAM,
    result_callback=on_recognized)

def display_text():
    last_detected = time.time()

    if time.time() - last_detected < delay:
        cv.putText(frame, text, position, cv.FONT_ITALIC, fontScale=1, color=(0, 0, 0), thickness=2)

def display_info(start_time):
    str0 = "Prepare Rock/Scissor/Paper for 3 seconds"
    # str1 = "Show your hand on the camera"
    display_text(frame, str0, position, 1, time.time())
    # display_text(frame, str1, position, 1, time.time())

    is_hand_detected()
    if is_hand_detected() != True:
        warn0 = "Hand not detected. Restart countdown"
        display_countdown()

def display_countdown():
    for i in range(3):
        display_text(frame, str(i), position, 1, time.time())

def is_hand_detected():
    if hands != None:
        return True

def determine_winner(user_choice, computer_choice):
    user_win_cnt = 0
    computer_win_cnt = 0

    if user_choice == computer_choice:
        pass
    elif user_choice == "rock" and computer_choice == "paper" or user_choice == "paper" and computer_choice == "scissors" or user_choice == "scissors" and computer_choice == "rock":
        computer_win_cnt += 1
    else:
        user_win_cnt += 1

    if user_win_cnt > 1:
        return True
    
    if computer_win_cnt > 1:
        return False
    
def choose_random_rps():
    choice = random.random()
    if choice >= 0 and choice < 1/3:
        return "rock"
    elif choice >= 1/3 and choice < 2/3:
        return "scissors"
    else:
        return "paper"

# start capturing
cap = cv.VideoCapture(0)

while cap.isOpened():
    start_time = time.time()
    print(start_time)
    ret, frame = cap.read()
    frame = cv.flip(frame, 1)
    # frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)

    if not ret:
        break

    # continue video capturing
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
    
    with GestureRecognizer.create_from_options(options) as recognizer:
        recognizer.recognize_async(mp_image, mp.Timestamp.from_seconds(time.time()).value)

    display_info(start_time)
    
    result = GestureRecognizerResult

    user, timestamp_recognized = on_recognized(result, frame, mp.Timestamp.from_seconds(time.time()).value)
    computer = choose_random_rps()
    determine_winner(user, computer)

    k = cv.waitKey(1)
    if k == ord('q') :
        break
    cv.imshow('frame', frame)

cap.release()
cv.destroyAllWindows()