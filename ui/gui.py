import os
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pygame
from actions import ACTIONS

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
SOUND_PATH = os.path.join(ASSETS_DIR, "sound.mp3")

pygame.mixer.init()

def play_sound():
    pygame.mixer.music.load(SOUND_PATH)
    pygame.mixer.music.play()

def show_meme(image_name):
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
    root = tk.Tk()
    root.title("Openhand as a Service")

    label = tk.Label(root, text="Select a corporate nonsense action:", font=("Arial", 14))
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

if __name__ == "__main__":
    launch_gui()
