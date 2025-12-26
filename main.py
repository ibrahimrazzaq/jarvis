# main.py - Jarvis AI Android App using Kivy with Gemini API

import kivy
kivy.require('2.0.0')

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.camera import Camera
from kivy.clock import Clock
from kivy.core.audio import SoundLoader
from kivy.utils import platform

import speech_recognition as sr
import google.generativeai as genai
import cv2
import numpy as np
import face_recognition
import os
import pickle
from gtts import gTTS
import io
import pygame  # For playing TTS on Android

# Google Gemini API Key - Replace with your actual key
genai.configure(api_key='AIzaSyD9CBNjoHaP_gbw-VUYxTFAcFPxklKWEZI')
model = genai.GenerativeModel('gemini-1.5-flash')

# Known faces directory
KNOWN_FACES_DIR = 'known_faces'
if not os.path.exists(KNOWN_FACES_DIR):
    os.makedirs(KNOWN_FACES_DIR)

# Load known faces
known_face_encodings = []
known_face_names = []

def load_known_faces():
    for file in os.listdir(KNOWN_FACES_DIR):
        if file.endswith('.jpg') or file.endswith('.png'):
            image = face_recognition.load_image_file(os.path.join(KNOWN_FACES_DIR, file))
            encoding = face_recognition.face_encodings(image)[0]
            known_face_encodings.append(encoding)
            known_face_names.append(file.split('.')[0])

load_known_faces()

class JarvisApp(BoxLayout):
    def __init__(self, **kwargs):
        super(JarvisApp, self).__init__(**kwargs)
        self.orientation = 'vertical'

        self.label = Label(text='Welcome to Jarvis AI', font_size=24)
        self.add_widget(self.label)

        self.talk_button = Button(text='Talk', font_size=24, size_hint=(1, 0.2))
        self.talk_button.bind(on_press=self.on_talk_press)
        self.add_widget(self.talk_button)

        self.camera = Camera(play=True, resolution=(640, 480))
        self.add_widget(self.camera)

        # Schedule face recognition
        Clock.schedule_interval(self.recognize_faces, 1.0)

        self.current_user = None

    def on_talk_press(self, instance):
        self.label.text = 'Listening...'
        self.recognize_speech()

    def recognize_speech(self):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            try:
                audio = recognizer.listen(source, timeout=5)
                text = recognizer.recognize_google(audio)
                self.label.text = f'You said: {text}'
                self.get_ai_response(text)
            except sr.UnknownValueError:
                self.label.text = 'Could not understand audio'
            except sr.RequestError:
                self.label.text = 'Speech recognition service unavailable'

    def get_ai_response(self, query):
        try:
            response = model.generate_content(query)
            ai_text = response.text
            self.label.text = ai_text
            self.speak_response(ai_text)
        except Exception as e:
            self.label.text = f'Error: {str(e)}'

    def speak_response(self, text):
        greeting = f"{self.current_user}, " if self.current_user else ""
        full_text = greeting + text
        tts = gTTS(text=full_text, lang='en')
        fp = io.BytesIO()
        tts.write_to_fp(fp)
        fp.seek(0)
        pygame.mixer.init()
        pygame.mixer.music.load(fp)
        pygame.mixer.music.play()

    def recognize_faces(self, dt):
        if self.camera.texture:
            # Capture frame
            buf = self.camera.texture.pixels
            img = np.frombuffer(buf, dtype=np.uint8)
            img = img.reshape((self.camera.texture.height, self.camera.texture.width, 4))
            img = cv2.cvtColor(img, cv2.COLOR_RGBA2RGB)
            img = cv2.flip(img, 0)  # Flip if needed

            # Find faces
            face_locations = face_recognition.face_locations(img)
            face_encodings = face_recognition.face_encodings(img, face_locations)

            for face_encoding in face_encodings:
                matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
                name = "Unknown"
                if True in matches:
                    first_match_index = matches.index(True)
                    name = known_face_names[first_match_index]
                self.current_user = name
                self.label.text = f'Hello {name}'
                break  # Assuming one face for simplicity

class JarvisAIApp(App):
    def build(self):
        return JarvisApp()

if __name__ == '__main__':
    JarvisAIApp().run()
