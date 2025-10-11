"""Tkinter-based GUI for Openhand as a Service."""

import os
import sys
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pygame

# Make sure project root (with dash) is importable
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from actions import ACTIONS  # pylint: disable=wrong-import-position, import-error

BASE_DIR = PROJECT_ROOT
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
SOUND_PATH = os.path.join(ASSETS_DIR, "sound.mp3")

pygame.mixer.init()


def play_sound():
    """Play the predefined MP3 sound."""
    pygame.mixer.music.load(SOUND_PATH)
    pygame.mixer.music.play()


def show_meme(image_name):
    """Display the selected meme image and play the sound."""
    meme_path = os.path.join(ASSETS_DIR, image_name)
    if not os.path.exists(meme_path):
        messagebox.showerror("Error", f"Image not found: {image_name}")
        return

    meme_window = tk.Toplevel()
    meme_window.title("Openhand Reaction")

    img = Image.open(meme_path)
    photo = ImageTk.PhotoImage(img)

    label = tk.Label(meme_window, image=photo)
    label.image = photo
    label.pack()

    play_sound()


def launch_gui():
    """Start the main window and render all buttons."""
    root = tk.Tk()
    root.title("Openhand as a Service")

    label = tk.Label(
        root, text="Select a corporate nonsense action:", font=("Arial", 14)
    )
    label.pack(pady=20)

    for action in ACTIONS:
        btn = tk.Button(
            root,
            text=action["text"],
            width=80,
            height=2,
            bg="lightgrey",
            command=lambda img=action["image"]: show_meme(img),
        )
        btn.pack(pady=5)

    root.mainloop()
