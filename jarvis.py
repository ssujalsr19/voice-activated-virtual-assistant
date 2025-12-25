# JARVIS - VOICE-ACTIVATED VIRTUAL ASSISTANCE

import speech_recognition as sr #converts spoken voice into text
import webbrowser # open websites in default browser
import pyttsx3 # converts text into spoken voice
import musicLibrary # plays and manages audio music files
import requests # sends HTTP requests to APIs and websites
from openai import OpenAI # connects your program to OpenAI modeles for AI responses

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "news api" # enter your news API here

def speak(text):
    engine.say(text)
    engine.runAndWait()

# generate AI responses

def aiProcess(command):
    client = OpenAI (api_key = "chatgpt api") # enter your ChatGPT API here

    completion = client.chat.completions.create(
        model = "gpt-3.5-turbo",
        messages = [
            {"role": "system","content": "You are a virtual assistant named JARVIS skilled in general tasks like Alexa and Google Gemini. Give short responses"},
            {"role" : "user", "content": command}
        ]
    )

    return (completion.choice[0].message.content)

# open websites in default browser

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkdin" in c.lower():
        webbrowser.open("https://linkdin.com")

    # play added music from musicLibrary

    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)

    # fetch news and give top headlines

    elif "news" in c.lower():
        r = requests.get("https://newsapi.org/v2/top-headlines?country=in&apiKey=",newsapi)
        if r.status_code == 200:
            data = r.json()
            articles = data.get("articles", [])
            for article in articles:
                speak (article["title"])
    else:
        output = aiProcess (c)
        speak (output)

# activate JARVIS if we call JARVIS

if (__name__ == "__main__"):
    speak("Initializing JARVIS.......")
    while True:
        r = sr.Recognizer()
        print ("recognizing...")
        try:
            with sr.Microphone() as source:
                print ("Listening...")
                audio = r.listen(source, timeout=3, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):
                speak("Yes Sir...")
                with sr.Microphone() as source:
                    print ("JARVIS Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    processCommand(command)
        except Exception as e:
            print ("Error; {0}".format(e))