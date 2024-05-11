import mediapipe as mp
import cv2 as cv

import random
import datetime
import time
from path import model_path

# set options for gesture recognizer model
BaseOptions = mp.tasks.BaseOptions
GestureRecognizer = mp.tasks.vision.GestureRecognizer
GestureRecognizerOptions = mp.tasks.vision.GestureRecognizerOptions
GestureRecognizerResult = mp.tasks.vision.GestureRecognizerResult
VisionRunningMode = mp.tasks.vision.RunningMode

# set options for showing text
info_position = (150, 250)
gesture_name_position = (1000, 100)
computer_choice_position = (150, 300)

# initialize values to use
detected_gesture = ""
user_choice = None
computer_choice = None
user_win = None
computer_win = None
game_played = False

# text for information
text_idx = 0
text = [
        "Prepare Rock/Scissor/Paper in 3 seconds",
        "Prepare Rock/Scissor/Paper in 3 seconds",
        "Prepare Rock/Scissor/Paper in 3 seconds",
        "3",
        "2",
        "1"
    ]

# text for showing game result
show_win_lose = [
    "You Won!",
    "Computer Won!",
    "Tied!",
    "You didn't play."
]

# callback function for GestureRecognizer
def on_recognized(result, image, timestamp):
    global detected_gesture
    gestures = result.gestures
    for gesture in gestures:
        detected_rps = [category.category_name for category in gesture]
        gesture = detected_rps[0]
        
        if gesture in ['rock', 'scissors', 'paper']:
            # print("gesture =", gesture)
            detected_gesture = gesture
            return gesture

        # else:
            # print()    

# use gesture recognizer with options below    
options = GestureRecognizerOptions(
    base_options = BaseOptions(model_asset_path = model_path),
    running_mode = VisionRunningMode.LIVE_STREAM,
    result_callback = on_recognized
)           

def play_game(user_gesture):
    global user_win
    global computer_win
    global user_choice
    global computer_choice

    user_choice = user_gesture
    
    # make decision of computer
    p = random.random()
    if p >= 0 and p < 1/3:
        computer_choice = 'rock'
    elif p >= 1/3 and p < 2/3:
        computer_choice = 'scissors'
    else:
        computer_choice = 'paper'
    
    # print("computer choice is", computer_choice)

    # compare choices
    # no hands on camera
    if user_gesture not in ['rock', 'scissors', 'paper']:
        user_win = False
        computer_win = False
    
    # ties
    elif user_gesture == computer_choice:
        user_win = True
        computer_win = True

    # computer wins
    elif user_gesture == "rock" and computer_choice == "paper" or user_gesture == "paper" and computer_choice == "scissors" or user_gesture == "scissors" and computer_choice == "rock":
        user_win = False
        computer_win = True

    # user wins
    else:
        user_win = True
        computer_win = False
    
    return user_win, computer_win

# start video capturing
cap = cv.VideoCapture(0)
last_text_time = datetime.datetime.now()
text_display = False # default

with GestureRecognizer.create_from_options(options) as recognizer:

    while cap.isOpened():
        ret, frame = cap.read()
        frame = cv.flip(frame, 1)

        if not ret:
            break
        
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)

        now = datetime.datetime.now()
        elapsed_time = now - last_text_time

        # run GestureRecognizer task
        recognize = recognizer.recognize_async(mp_image, mp.Timestamp.from_seconds(time.time()).value)

        # change text every 1 second
        if elapsed_time.total_seconds() >= 0.7 and text_idx < len(text):
            last_text_time = now
            text_display = not text_display

            if text_display:
                text_idx += 1

        # show text in info_text
        if text_display and text_idx < len(text):
            cv.putText(frame, text[text_idx], info_position, cv.FONT_ITALIC, fontScale=2, color=(255, 0, 0), thickness=4)
        
        # runs only once
        if not game_played and text_idx == len(text):
            user_win, computer_win = play_game(detected_gesture)
            game_played = True

        # user won
        if user_win == True and computer_win == False:
            cv.putText(frame, show_win_lose[0], info_position, cv.FONT_ITALIC, fontScale=2, color=(0, 255, 0), thickness=4)
            cv.putText(frame, "computer's choice: " + computer_choice, computer_choice_position, cv.FONT_ITALIC, fontScale=1, color=(0, 0, 255), thickness=2)

        # computer won
        elif user_win == False and computer_win == True:
            cv.putText(frame, show_win_lose[1], info_position, cv.FONT_ITALIC, fontScale=2, color=(0, 0, 255), thickness=4)
            cv.putText(frame, "computer's choice: " + computer_choice, computer_choice_position, cv.FONT_ITALIC, fontScale=1, color=(0, 0, 255), thickness=2)

        # tied
        elif user_win == True and computer_win == True: # tie
            cv.putText(frame, show_win_lose[2], info_position, cv.FONT_ITALIC, fontScale=2, color=(255, 0, 0), thickness=4)
            cv.putText(frame, "computer's choice: " + computer_choice, computer_choice_position, cv.FONT_ITALIC, fontScale=1, color=(0, 0, 255), thickness=2)

        # User didn't show hand
        elif user_win == False and computer_win == False:
            cv.putText(frame, show_win_lose[3], info_position, cv.FONT_ITALIC, fontScale=2, color=(0, 0, 255), thickness=4)

        # show detected gesture on frame
        if not game_played:
            cv.putText(frame, "your choice? : " + detected_gesture, gesture_name_position, cv.FONT_ITALIC, fontScale=1, color=(0, 255, 0), thickness=2)
        else:
            cv.putText(frame, "your final choice : " + user_choice, gesture_name_position, cv.FONT_ITALIC, fontScale=1, color=(0, 255, 0), thickness=2)
        

        k = cv.waitKey(1)
        if k == ord('q'):
            break
        cv.imshow("frame", frame)
        
    cap.release()
    cv.destroyAllWindows()