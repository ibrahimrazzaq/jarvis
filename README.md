# Jarvis AI Android App

This is a fully functional Android mobile app built with Python and Kivy, mimicking Jarvis AI. It includes voice input, AI responses via Google Gemini API, text-to-speech output, and face recognition.

## Features

- Clean, mobile-friendly GUI with a "Talk" button
- Voice input using the device's microphone
- AI responses powered by Google Gemini API
- Voice output using text-to-speech (gTTS and pygame)
- Face recognition using the device camera to identify users
- AI responses addressed to recognized users (e.g., "John, your answer is ...")
- Optional background service for continuous listening and face recognition
- Ready for Buildozer to convert to APK

## Setup

1. Install Buildozer:
   ```
   pip install buildozer
   ```

2. Install dependencies (some may need manual installation for Android):
   - kivy
   - speech_recognition
   - google-generativeai
   - opencv-python
   - face_recognition (requires dlib, cmake)
   - gtts
   - pygame
   - numpy

3. Replace 'YOUR_GEMINI_API_KEY' in main.py and service.py with your actual Google Gemini API key.

4. Add known face images to the 'known_faces' directory. Name the files as the user's name (e.g., john.jpg).

## Building the APK

1. Navigate to the project directory:
   ```
   cd jarvis_app
   ```

2. Initialize Buildozer (if needed):
   ```
   buildozer init
   ```
   (But we already have buildozer.spec)

3. Build the APK:
   ```
   buildozer android debug
   ```

4. The APK will be in the 'bin' directory.

## Permissions

The app requires:
- INTERNET: For API calls
- RECORD_AUDIO: For voice input
- CAMERA: For face recognition

## Notes

- Face recognition uses the face_recognition library, which may require additional setup for Android builds.
- TTS uses gTTS and pygame; ensure compatibility on Android.
- The background service is declared but minimally implemented; expand as needed.
- Test on a real device for best results.

## Code Structure

- main.py: Main app with GUI and functionality
- service.py: Background service
- buildozer.spec: Buildozer configuration
- known_faces/: Directory for user face images
