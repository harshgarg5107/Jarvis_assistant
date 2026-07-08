# .\env1\Scripts\activate.ps1    for activate
import speech_recognition as sr
import webbrowser
import pyttsx3
import music_lib
import requests
from google import genai
from env import api_key
client = genai.Client(api_key=f"{api_key}")

engine=pyttsx3.init()


def speak(text):
    engine.say(text)
    engine.runAndWait()

def ai_process(command):
    interaction = client.interactions.create(
        model="gemini-2.5-flash",
        input=f"{command} in 2 lines")
    return(interaction.output_text)


def processcmd(text):
    #opening google
    if ("open google" in text.lower()):
        speak("opening google")
        webbrowser.open("https://google.com")
    # opening facebook
    elif ("open facebook" in text.lower()):
        speak("opening facebook")
        webbrowser.open("https://facebook.com")
    #opening whatsapp
    elif ("open whatsapp" in text.lower()):
        speak("opening whatsapp")
        webbrowser.open("https://web.whatsapp.com")
    #opening instagram
    elif ("open instagram" in text.lower()):
        speak("opening instagram")
        webbrowser.open("https://instagram.com")
    #playing music
    elif ("play" in text.lower()):
        speak("playing music")
        song=text.lower().split(" ")[1]
        link=music_lib.music[song]
        webbrowser.open(link)
    #news
    # elif ("news" in text.lower()):
    #     recgnizer=requests.get("    ")        
    else:
        #let gemini handle the request
        try:
            response = ai_process(cmd)

            print(response)

            speak(response)

        except Exception as e:
            print("Gemini Error :", e)

            speak("Sorry, I cannot access Gemini right now.")
            
if (__name__ =="__main__"):

    speak("HEllO welcome to programming")

    #obtain audio from microphone 
    recgnizer=sr.Recognizer()

    while True:

        with sr.Microphone() as source:
            recgnizer.adjust_for_ambient_noise(source, duration=1)
            print("Say something!")
            print("recording")
            audio = recgnizer.listen(source,phrase_time_limit=3)   
        print("finished") 
        

        try:
            call=recgnizer.recognize_google(audio)
            print("google heard",call)
            if ('jarvis' in call.lower() ):
                print("yaa")
                speak("yaa")
                print("working")

                with sr.Microphone() as source:
                    print("Say something!")
                    audio = recgnizer.listen(source,phrase_time_limit=3)   
                 
                cmd=recgnizer.recognize_google(audio)
                
                if ('break' in cmd.lower() ):
                    print("ending terminal")
                    speak("ending terminal")
                    break
                else:
                    processcmd(cmd)
            if ('break' in call.lower() ):
                    print("ending terminal")
                    speak("ending terminal")
                    break
                

                
        except sr.UnknownValueError:
            print("Google Speech Recognition could not understand audio")

        except sr.WaitTimeoutError:
            print("No speech detected. Please speak louder or sooner.")

        except sr.RequestError as e:
            print("Could not request results from Google Speech Recognition service; {0}".format(e))