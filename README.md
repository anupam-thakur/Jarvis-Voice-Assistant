# Jarvis Voice Assistant (Python)

A simple voice-controlled desktop assistant built with Python. It listens for the wake word **Jarvis**, recognizes spoken commands, opens selected websites, and plays songs from a small music library.

## Features
- Voice recognition using SpeechRecognition
- Text-to-speech responses using pyttsx3
- Opens Google, YouTube, LinkedIn, and Facebook
- Plays songs from the built-in music library

## Technologies
- Python
- SpeechRecognition
- pyttsx3
- PyAudio
- PyWhatKit (listed as an optional dependency; current code does not use it)
- webbrowser (Python standard library)

## Project files
- `main.py` — voice assistant and command handling
- `MusicLibrary.py` — song names and YouTube links
- `requirements.txt` — Python dependencies

## Setup
1. Install Python 3.
2. Open this folder in VS Code.
3. Open the VS Code terminal and install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the assistant:

   ```bash
   python main.py
   ```

A working microphone and internet connection are required for Google speech recognition. PyAudio installation can vary by operating system.

## Example voice commands
First say **Jarvis**, then try:
- `open Google`
- `open YouTube`
- `open LinkedIn`
- `open Facebook`
- `play shape of you`
- `play kesariya`

## Maintainer
**Anupam Thakur** — project setup, maintenance, and further customization.

## Original attribution
This project archive contained an MIT license and README crediting **Nikhil Kanojia**. The original copyright and license notice are retained in `LICENSE`; this README identifies Anupam Thakur as the maintainer, not as the original sole author.
