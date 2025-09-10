import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import musicLibrary
import requests
from gtts import gTTS
import pygame
import os

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "4d9f3a4c1358408cb48fc7a21859dd6c"

def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3') 

    # Initialize Pygame mixer
    pygame.mixer.init()

    # Load the MP3 file
    pygame.mixer.music.load('temp.mp3')

    # Play the MP3 file
    pygame.mixer.music.play()

    # Keep the program running until the music stops playing
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    
    pygame.mixer.music.unload()
    os.remove("temp.mp3") 

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
        if r.status_code == 200:
            # Parse the JSON response
            data = r.json()
            
            # Extract the articles
            articles = data.get('articles', [])
            
            # Print the headlines
            for article in articles:
                speak(article['title'])
    else:
        pass


if __name__ == "__main__":
    speak("Initializing Jarvis....")
    while True:
        
        r = sr.Recognizer()
        print("recognizing...")
        try:

            with sr.Microphone() as source:
                print("Listening...")
                r.adjust_for_ambient_noise(source)  # Helps reduce background noise
                audio = r.listen(source, timeout=5,phrase_time_limit=3)
            word = r.recognize_google(audio)  
            # print(f"You said: {command}")
            if(word.lower() == "jarvis"):
                speak("Ya")
                # time.sleep(0.5)
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    r.adjust_for_ambient_noise(source)  # Helps reduce background noise
                    audio = r.listen(source)
                    command = r.recognize_google(audio)  

                    processCommand(command)

                
        except sr.UnknownValueError:
            print("Jarvis could not understand the audio.")
        except sr.RequestError as e:
            print(f"Error: {e}")
