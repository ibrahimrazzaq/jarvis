# service.py - Background service for Jarvis AI

from kivy import platform
from kivy.logger import Logger
from kivy.uix.service import Service

import speech_recognition as sr
import google.generativeai as genai
import cv2
import numpy as np
import face_recognition
import os
from gtts import gTTS
import io
import pygame

# Google Gemini API Key - Replace with your actual key
genai.configure(api_key='YOUR_GEMINI_API_KEY')
model = genai.GenerativeModel('gemini-1.5-flash')

# Known faces directory
KNOWN_FACES_DIR = 'known_faces'
known_face_encodings = []
known_face_names = []

def load_known_faces():
    if os.path.exists(KNOWN_FACES_DIR):
        for file in os.listdir(KNOWN_FACES_DIR):
            if file.endswith('.jpg') or file.endswith('.png'):
                image = face_recognition.load_image_file(os.path.join(KNOWN_FACES_DIR, file))
                encoding = face_recognition.face_encodings(image)[0]
                known_face_encodings.append(encoding)
                known_face_names.append(file.split('.')[0])

load_known_faces()

class JarvisService(Service):
    def on_create(self):
        Logger.info('JarvisService: Service created')

    def on_start(self, *args):
        Logger.info('JarvisService: Service started')
        # Here you can start background listening or face recognition
        # For simplicity, this is a placeholder

    def on_destroy(self):
        Logger.info('JarvisService: Service destroyed')

if __name__ == '__main__':
    JarvisService().run()
