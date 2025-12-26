[app]

# (str) Title of your application
title = Jarvis AI

# (str) Package name
package.name = jarvisai

# (str) Package domain (needed for android/ios packaging)
package.domain = org.example

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas

# (str) Application versioning (method 1)
version = 0.1

# (list) Application requirements
requirements = python3,kivy,android,speech_recognition,google-generativeai,opencv-python,face_recognition,gtts,pygame,numpy

# (str) Supported orientation (one of landscape, sensorLandscape, portrait or all)
orientation = portrait

# (list) List of service to declare
services = JarvisService:service.py

#
# Android specific
#

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (list) Permissions
android.permissions = INTERNET,RECORD_AUDIO,CAMERA

# (int) Target Android API, should be as high as possible.
android.api = 31

# (int) Minimum API your APK will support.
android.minapi = 21

# (str) Android arch to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
arch = armeabi-v7a

# activate --keep-screen-on
android.wakelock = True

# deactivate the compilation of python to .pyc files, and the stripping of .so libs
android.debug = True
