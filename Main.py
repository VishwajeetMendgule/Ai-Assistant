import speech_recognition as sr
import os
import pyttsx3 as p
import webbrowser as wb
import datetime as dt
import requests
from pywhatkit import playonyt
import Chat
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())

engine = p.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
rate = engine.getProperty('rate')
engine.setProperty('rate', rate-90)
   

def say(audio):
    engine.say(audio)
    engine.runAndWait()

def take():
    c = sr.Recognizer()
    with sr.Microphone() as source:
        # c.pause_threshold = 1
        audio = c.listen(source)
        try:
           reply = c.recognize_google(audio,language ="en-in")
           return reply        
        except sr.UnknownValueError:
            return "I could not understand what you said."
        except Exception as e:
            return f"Error: {e}"
         
    
def song(name): # song play on youtube
    playonyt(name)


def openAS():
    sites = []
    with open(r"Apps&Sites.txt", "r") as f: #Raw String
         for line in f:
            name, url = line.strip().split(" = ")
            sites.append([name.lower(), url])
    return sites

def temp(city):
    try:
        key = os.getenv("whether_key")
        url = f'http://api.weatherapi.com/v1/current.json?key={key}&q={city}'
        r = requests.get(url).json()
        return  f'{r["current"]["condition"]["text"]} {r["current"]["temp_c"]}' 
    except Exception as e:
        return(f"Sorry {e} Can you repeat")    
    

AppsSites = openAS()
executed = False
say("Hey! How May I Help you today?") # say Hi to user 

while True:
        print("Listening..")
        query = take()
        # query = input()
        print(query)
        for value,url in AppsSites:
            if f"Open {value}".lower() in query.lower():
                if url in 'None':
                 os.system(f"start {value}")
                 executed = True
                 break
                else:
                    wb.open(url)
                    executed = True
                    break
        if "stop" in query:
             say("Thank you for using AI")
             break
        elif "time" in query.lower():
             executed = True
             timeh = dt.datetime.now().strftime("%H")
             timem = dt.datetime.now().strftime("%M")
             say(f"{timeh} hours and {timem} minutes")
        elif "date" in query.lower():
             executed = True
             date = dt.datetime.now().strftime("%d %B %Y")
             say(f"Todays date is {date}")
        elif "weather"  in query.lower():
             city = query.split(" ")[-1]
             say(f'{temp(city).split(" ")[0]} With Current Temperature in  {temp(city).split(" ")[1]} degree celcius')          
        elif "play" in query:
             executed = True
             song(query.replace("play ", ""))            
        if not executed:    
          say(Chat.aichat(query))

engine.stop()
engine = None

