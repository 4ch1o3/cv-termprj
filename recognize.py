import cv2 as cv
import mediapipe as mp
from mediapipe.tasks.python.vision import GestureRecognizer as gr
from path import model_path
import time

model = model_path

class Recognizer:
    def __init__(self, frame):
        self.frame = frame

    def recognizer(frame):
        timestamp_ms = int(time.time() * 1000)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
        gr.recognize_async(mp_image, timestamp_ms)
