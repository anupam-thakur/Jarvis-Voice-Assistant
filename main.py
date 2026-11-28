import speech_recognition as sr
import webbrowser
import pyttsx3
import MusicLibrary

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def process_command(c):
    c = c.lower().strip()
    print("You said:", c)

    if "google" in c:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "facebook" in c:
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")

    elif "linkedin" in c:
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")

    elif "youtube" in c:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "play" in c:
        song = c.replace("play", "").strip()
        link = MusicLibrary.music.get(song)

        if link:
            speak(f"Playing {song}")
            webbrowser.open(link)
        else:
            speak("Song not found")

    else:
        speak("Command not recognized")


if __name__ == "__main__":
    speak("Initializing Jarvis")

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                recognizer.adjust_for_ambient_noise(source)
                audio = recognizer.listen(source)

            word = recognizer.recognize_google(audio)
            print("Wake word:", word)

            if word.lower() == "jarvis":
                speak("Yes")

                with sr.Microphone() as source:
                    print("Listening...")
                    recognizer.adjust_for_ambient_noise(source, duration=1)
                    audio = recognizer.listen(source)

                command = recognizer.recognize_google(audio)
                process_command(command)

        except Exception as e:
            print("Error:", e)