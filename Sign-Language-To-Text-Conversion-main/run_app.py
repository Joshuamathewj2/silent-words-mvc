"""
run_app.py
Launches the Application class directly, bypassing the __main__ block in
Application.py which opens the webbrowser and starts the Flask bridge.

This means: only the OpenCV + Tkinter camera window opens. No web navigation.
"""
import os
import sys

# Ensure we can import from the same directory
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from Application import Application

print("[run_app] Starting Sign Language camera window...")
Application().root.mainloop()
