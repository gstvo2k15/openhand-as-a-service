# Openhand as a Service

A satirical Python GUI project mocking typical corporate nonsense actions.

Each button represents an absurd IT decision. When clicked, it opens a José Mota meme (JPEG) and plays a sound effect.

![Alt text](openhand_project.png)


## Features
- GUI built with Tkinter
- Simple modular structure
- Each button triggers a JPEG meme and MP3 sound

## Project Structure
```
openhand/
├── main.py
├── actions.py
├── ui/
│   └── gui.py
├── assets/
│   ├── mota1.jpeg
│   ├── mota2.jpeg
│   ├── mota3.jpeg
│   └── sound.mp3
└── README.md
```

## Installation
```bash
sudo apt install -yqq python3-tk python3.10-venv
python3.10 -m venv openhand
source openhand/bin/activate
pip install pillow pygame
```

## Usage
```bash
python main.py
```

## Example Actions
1. Call the on-call guard at 4 a.m. on a Saturday for something related to lower environments.
2. Raise a P1 incident because of a development server.
3. Blame a database connection failure on a patch applied one month ago.

## Tech Stack
- Python 3
- Tkinter
- Pillow
- Pygame


### Windows Setup and Execution
1️⃣ Create and activate a virtual environment

```bash
python -m venv openhand
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\openhand\Scripts\Activate.ps1
```

2️⃣ Install dependencies
`pip install pillow pygame`

3️⃣ Run the program
`python main.py`

4️⃣ Exit the environment when finished
`deactivate`


## License
MIT License.
