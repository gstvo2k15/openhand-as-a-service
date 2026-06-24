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
    """Start main GUI window."""
    root = tk.Tk()
    root.title("Openhand as a Service")
    root.geometry("1600x900")

    left_frame = tk.Frame(root, width=520)
    left_frame.pack(side="left", fill="y", padx=30, pady=30)
    left_frame.pack_propagate(False)

    right_frame = tk.Frame(root)
    right_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)

    image_label = tk.Label(right_frame)
    image_label.pack(expand=True)

    hide_job = None

    def clear_meme():
        """Clear displayed meme."""
        image_label.config(image="")
        image_label.image = None

    def update_meme(image_name):
        """Update meme image, play sound, and hide it after five seconds."""
        nonlocal hide_job

        meme_path = os.path.join(ASSETS_DIR, image_name)

        if not os.path.exists(meme_path):
            messagebox.showerror("Error", f"Image not found: {image_name}")
            return

        if hide_job is not None:
            root.after_cancel(hide_job)

        img = Image.open(meme_path)
        img.thumbnail((1000, 800))

        photo = ImageTk.PhotoImage(img)

        image_label.config(image=photo)
        image_label.image = photo

        play_sound()

        hide_job = root.after(5000, clear_meme)

    title = tk.Label(
        left_frame,
        text="Select a corporate nonsense action:",
        font=("Arial", 24, "bold"),
        wraplength=460,
        justify="center",
    )
    title.pack(pady=(10, 40))

    for action in ACTIONS:
        btn = tk.Button(
            left_frame,
            text=action["text"],
            font=("Arial", 15, "bold"),
            wraplength=430,
            justify="left",
            anchor="w",
            height=5,
            width=42,
            padx=18,
            pady=14,
            command=lambda img=action["image"]: update_meme(img),
        )
        btn.pack(fill="x", pady=12)

    root.mainloop()