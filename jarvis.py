import pyttsx3
import speech_recognition as sr
import datetime
import os
import cv2
import webbrowser
import random
from requests import get
import wikipedia
import pywhatkit as kit
import smtplib
import sys
import time
import vlc
import os
import os




import pyjokes
import requests
import instaloader
import pyautogui
import pyaudio
import threading
import winsound

import openai
from PyQt5 import QtWidgets, QtCore, QtGui
from PyQt5.QtCore import QTimer, QTime, QDate, Qt
from PyQt5.QtGui import QMovie
from PyQt5.QtWidgets import QMainWindow, QApplication
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from PyQt5.uic import loadUiType
from jarvisUi import  Ui_MainWindow
from bs4 import BeautifulSoup



# Initialize pyttsx3 engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Set voice to last available one

# OpenAI API Key
openai.api_key = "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"

def chat_with_gpt(prompt):
    try:
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=prompt,
            max_tokens=150,
            temperature=0.7
        )
        return response.choices[0].text.strip()
    except Exception as e:
        return f"Error: {e}"

# Function to speak
def speak(audio):
    engine.say(audio)
    engine.runAndWait()

# Function to wish the user
def wish():
    hour = int(datetime.datetime.now().hour)
    tt = time.strftime("%I:%M %p")
    
    if 0 <= hour <= 12:
        speak(f"Good morning, it's {tt}")
    elif 12 < hour < 18:
        speak(f"Good afternoon, it's {tt}")
    else:
        speak(f"Good evening, it's {tt}")
    
    speak("I am Jarvis sir. Please tell me how can I help you?")

# Function to send email
def sendEmail(to, content):
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls()
        server.login('YOUR EMAIL ADDRESS', 'YOUR PASSWORD')
        server.sendmail('YOUR EMAIL ADDRESS', to, content)
        server.close()
        speak("Email has been sent.")
    except Exception as e:
        speak("Sorry sir, I am not able to send this email.")
        print(f"Error: {e}")
        
news_requested = False  



def search_wikihow(query, max_results=10, lang="en"):
    return list(search_wikihow(query, max_results, lang))  

# Function to get the latest news
def news():
    main_url = 'http://newsapi.org/v2/top-headlines?sources=techcrunch&apikey=07e0756353fb4c1f86c3b465d0e426a7'
    
    main_page = requests.get(main_url).json()
    #print(main_page)
    articles = main_page["articles"]
    #print(articles)
    head = []
    day=["first","second","third","fourth","fifth","sixth","seventh","eighth","ninth","tenth"]
    for ar in articles:
        head.append(ar["title"])
    for i in range (len(day)):
          news_text = f"Today's {day[i]} news is: {head[i]}"
          print(news_text)
          speak(news_text)

class MainThread(QThread):
    def __init__(self):
        super(MainThread, self).__init__()
    
    def run(self):
        #self.TaskExecution()
        speak("please say wake up to continue")
        while True:
            self.query = self.takecommand()
            if "wake up" in self.query or "are you there" in self.query or "hello" in self.query or "good morning" in self.query or "good afternoon" in self.query or "good evening" in self.query:
                self.TaskExecution()

    # Function to take command from the user
    def takecommand(self):
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            r.pause_threshold = 2
            audio = r.listen(source, timeout=5, phrase_time_limit=8)
        
        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language='en-in')
            print(f"User said: {query}")
            return query
        except Exception as e:
            print("Say that again please...")
            return "none"

    # Main Task Execution function
    def TaskExecution(self):
        try:
            wish()
            while True:
                self.query = self.takecommand().lower()

                if "open notepad" in self.query:
                    npath = "C:\\WINDOWS\\system32\\notepad.exe"
                    os.startfile(npath)

                elif "open adobe reader" in self.query:
                    apath = "C:\\Program Files (x86)\\Adobe\\Reader 11.0\\Reader\\AcroRd32.exe"
                    os.startfile(apath)

                elif "open command prompt" in self.query:
                    os.system("start cmd")

                elif "open camera" in self.query:
                    cap = cv2.VideoCapture(0)
                    while cap.isOpened():
                        ret, img = cap.read()
                        cv2.imshow('Webcam', img)
                        if cv2.waitKey(1) & 0xFF == 27:
                            break
                    cap.release()
                    cv2.destroyAllWindows()

                elif "play songs" in self.query or "play music" in self.query:
                    music_dir = "F:\\music"
                    songs = os.listdir(music_dir)
                    for song in songs:
                        if song.endswith('.mp3'):
                            os.startfile(os.path.join(music_dir, song))
                            
                elif "play movie" in self.query or "play a movie" in self.query:
                    movie_dir = "F:\\Recycle Bin"  # Your movie directory
                    movies = [file for file in os.listdir(movie_dir) if file.endswith(('.mp4', '.mkv', '.avi'))]
                    if movies:
                        speak("Playing a random movie from your collection.")
                        movie = random.choice(movies)
                        movie_path = os.path.join(movie_dir, movie)
                        speak(f"Now playing {movie}")
                        
                        # Use VLC for movie playback
                        player = vlc.MediaPlayer(movie_path)
                        player.play()
                        
                        # Keep the movie playing while Jarvis waits
                        while player.is_playing():
                            time.sleep(1)
                    else:
                        speak("Sorry, I couldn't find any movies in your specified folder.")
                        

                elif "ip address" in self.query:
                    ip = get('https://api.ipify.org').text
                    speak(f"Your IP address is {ip}")
                    
                elif "chat with gpt" in self.query or "ask gpt" in self.query:
                    speak("What would you like to ask?")
                    user_query = self.takecommand().lower()
                    gpt_response = chat_with_gpt(user_query)
                    speak(f"ChatGPT says: {gpt_response}")
                    print(f"ChatGPT: {gpt_response}")

                        
                    
                elif "open movie folder" in self.query or "open my movies" in self.query:
                    movie_dir = "F:\\Recycle Bin"
                    os.startfile(movie_dir)
                    speak("Opening your movie folder.")    

                elif "wikipedia" in self.query:
                    speak("Searching Wikipedia...")
                    self.query = self.query.replace("wikipedia", "")
                    results = wikipedia.summary(self.query, sentences=2)
                    speak(f"According to Wikipedia: {results}")

                elif "open google" in self.query:
                    speak("What should I search on Google?")
                    cm = self.takecommand().lower()
                    webbrowser.open(f"https://www.google.com/search?q={cm}")

                elif "send message" in self.query:
                    kit.sendwhatmsg("+918800837004", "This is a testing protocol", 0, 1)

                elif "tell me news" in self.query:
                    speak("Please wait, fetching the latest news...")
                    news()

                elif "tell me a joke" in self.query:
                    joke = pyjokes.get_joke()
                    speak(joke)

                elif "where am i" in self.query or "where are we" in self.query:
                    try:
                        ipAdd = requests.get('https://api.ipify.org').text
                        url = f'https://get.geojs.io/v1/ip/geo/{ipAdd}.json'
                        geo_request = requests.get(url)
                        geo_data = geo_request.json()
                        city = geo_data['city']
                        country = geo_data['country']
                        speak(f"Sir, I think we are in {city} city of {country}")
                    except Exception as e:
                        speak("Sorry sir, due to network issue I am unable to find where we are.")
                        
                elif "open chrome" in self.query:
                    # Open Chrome with a specific URL
                    webbrowser.open("https://www.google.com")
                    
                elif "open maps" in self.query:
                    webbrowser.open("https://maps.google.com/?authuser=0")
                    
                elif "open 3d earth" in self.query:
                    webbrowser.open("https://earth.google.com/web/?authuser=0")
                    
                elif "open gemini" in self.query:
                    webbrowser.open("https://gemini.google.com/?authuser=0&utm_source=app_launcher&utm_medium=owned&utm_campaign=base_all")   
                    
                            
                    
                    
                elif "open spotify" in self.query:
                    webbrowser.open("https://open.spotify.com")
                    
                elif "open instagram" in self.query:
                    webbrowser.open("https://www.instagram.com//")
                    
                elif "open youtube" in self.query:
                    webbrowser.open("https://www.youtube.com//")
                    
                elif "open stack overflow" in self.query:
                    webbrowser.open("https://stackoverflow.com//") 
                    
                elif "send message" in self.query:
                    kit.sendwhatmsg("+918800837004", "this is testing protocol",0,1) 
                    
                elif "play song on youtube" in self.query:
                    kit.playonyt("see you again")
                    
                elif "activate how to do mod" in self.query:
                    from pywikihow import search_wikihow
                    speak("How to do mode is activated please tell me what you want to know")
                    how = self.takecommand()
                    max_results = 1
                    how_to = search_wikihow(how, max_results)
                    assert len(how_to) == 1
                    how_to[0].print()
                    speak(how_to[0].summary) 
                    
                elif "how much power left" in self.query or "how much power we have" in self.query or "battery" in self.query:
                    import psutil
                    battery = psutil.sensors_battery()  # Call the function to get battery details
                    percentage = battery.percent  # Correct attribute name is 'percent'
                    
                    speak(f"Sir, our system has {percentage} percent battery.")
                    
                    if percentage >= 75:
                        speak("We have enough power to continue our work.")
                    elif 40 <= percentage < 75:
                        speak("We should connect our system to a charging point soon.")
                    elif 15 < percentage < 40:
                        speak("We don't have enough power to work for long. Please connect to charging.")
                    elif percentage <= 15:
                        speak("We have very low power. Please connect to a charger immediately.")
                        
                        
                elif "internet speed" in self.query:
                    import speedtest
                    st = speedtest.Speedtest()
                    dl = st.download()
                    up = st.upload()
                    speak(f"Sir we have {dl} bit per second downloading speed and {up} bit uploading speed") 
                    
                    
                elif "open mail" in self.query:
                    webbrowser.open("http://gmail.com//") 
                    
                    
                elif "no thanks" in self.query:
                    speak("thanks for using me sir, have a good day")
                    sys.exit()
                    
                elif "you can sleep now" in self.query:
                        speak("thanks for using me sir, have a good day")
                        sys.exit()  
                        
                        
                elif "thank you jarvis" in self.query:
                    speak("thank you sir it was my pleasure")
                    
                elif "how are you jarvis" in self.query or "jarvis how are you" in self.query:
                    speak("i am fine sir what about you")
                    
                elif "i am also fine" in self.query or "i am fine jarvis" in self.query:
                    speak("i am glad to hear that sir")
                    
                elif "i am not fine" in self.query or "i am feeling under the weather" in self.query or "i am not felling well" in self.query or "i am feeling blue" in self.query:
                    speak("i am sorry to hear that sir is there something i can chear you up with")           
                    
                    
                elif "temperature" in self.query:
                    search = "temperature in NCR"
                    url = f"https://www.google.com/search?q={search}"
                    r = requests.get(url)
                    date = BeautifulSoup(r.text,"html.parser")
                    temp = date.find("div",class_="BNeawe").text
                    speak(f"current {search} is {temp}") 
                    
                    
                elif "tell me a joke" in self.query:
                    joke = pyjokes.get_joke()
                    speak(joke)
                    
                elif "shut down the system" in self.query:
                    os.system("shutdown /s /t 5")
                    
                elif "restart the system" in self.query:
                    os.system("shutdown /r /t 5")
                    
                elif "sleep the system" in self.query:
                    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0") 
                     
                    
                    
                elif "switch the window" in self.query:
                    pyautogui.keyDown("alt")
                    pyautogui.press("tab")
                    time.sleep(1)
                    pyautogui.keyUp("alt")
                    
                    
                elif "open insta profile" in self.query or "open profile on insta" in self.query:
                    speak("sir please enter the user name correctly")
                    name = input("Enter the username here:")
                    webbrowser.open(f"www.instagram.com/{name}")
                    speak(f"Sir here is the profile of the user {name}")
                    time.sleep(5)
                    speak("sir would you like to download profile picture of this account.")
                    condition = self.takecommand().lower()
                    if "yes please" in condition:
                        mod = instaloader.Instaloader()
                        mod.download_profile(name,profile_pic_only=True)
                        speak ("i am done sir, profile picture is saved in our main folder.")
                    else:
                        pass
              
                    
                elif "take screenshot" in self.query or "take a screenshot" in self.query:
                    speak("sir, please tell me the name for this screenshot file")
                    name = self.takecommand().lower()
                    speak("please sir hold the screen for few seconds, i am taking screenshot")
                    time.sleep(3)
                    img = pyautogui.screenshot()
                    img.save(f"{name}.png")
                    speak("i am done sir this screenshot is saved in our main folder")       
                        
                    
                elif "take photo of me" in self.query:
                    
                    
                    cap = cv2.VideoCapture(0)
            
                    if not cap.isOpened():
                        
                        speak("Cannot access the camera")
                    else:
                        speak("get ready, picture will be taken in 5 sec")
                        time.sleep(5)
                        
                
                        ret, img = cap.read()
                        if ret:
                            
                    
                            cv2.imshow('Captured Image', img)
                    
                    
                            image_path = "captured_image.jpg"
                            cv2.imwrite(image_path, img)
                            speak("Picture has been taken and saved.")
                            print(f"Image saved at: {image_path}")
                                
                            
                            cv2.waitKey(0)
                            cv2.destroyAllWindows()
                        else:
                            
                            speak("Failed to capture image")
                
            
                    cap.release()
                    
                speak("sir do you have any other work")    
                                               
                                              
                                    
        
        except Exception as e:
            speak("An error occurred during task execution.")
            print(f"Error: {str(e)}")

startExecution = MainThread()

# GUI Class
class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui =  Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.startTask)
        self.ui.pushButton_2.clicked.connect(self.close)

    def startTask(self):
        self.ui.movie = QtGui.QMovie("F:\irongif\7LP8.gif")
        self.ui.label_3.setMovie(self.ui.movie)
        self.ui.movie.start()

        self.ui.movie = QtGui.QMovie("F:\irongif\After_Effects_Loading_Screen_Test_HOW_TO.gif")
        self.ui.label_3.setMovie(self.ui.movie)
        self.ui.movie.start()

        timer = QTimer(self)
        timer.timeout.connect(self.showTime)
        timer.start(1000)
        startExecution.start()

    def showTime(self):
        current_time = QTime.currentTime()
        current_date = QDate.currentDate()
        label_time = current_time.toString('hh:mm:ss')
        label_date = current_date.toString(Qt.ISODate)
        self.ui.textBrowser.setText(label_date)
        self.ui.textBrowser_2.setText(label_time)

app = QApplication(sys.argv)
jarvis = Main()
jarvis.show()
sys.exit(app.exec_())
