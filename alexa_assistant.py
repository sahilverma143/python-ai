import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import sys
import atexit

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Female voice
engine.setProperty('rate', 180)  # Speed of speech

def talk(text):
    print("Alexa:", text)
    engine.say(text)
    engine.runAndWait()

def take_command():
    listener = sr.Recognizer()
    command = ""
    try:
        with sr.Microphone() as source:
            talk("Listening...")
            listener.adjust_for_ambient_noise(source, duration=1)
            audio = listener.listen(source, timeout=5, phrase_time_limit=8)
            try:
                command = listener.recognize_google(audio).lower()
                print(f"You said: {command}")
            except sr.UnknownValueError:
                talk("Sorry, I didn't catch that.")
            except sr.RequestError:
                talk("Network error. Please check your internet.")
    except sr.WaitTimeoutError:
        talk("Listening timed out, please try again.")
    return command

def run_alexa():
    command = take_command()
    if not command:
        return

    print("Command:", command)

    if 'play' in command:
        song = command.replace('play', '').strip()
        talk('Playing ' + song)
        pywhatkit.playonyt(song)

    elif 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        talk('The current time is ' + time)

    elif 'search for' in command or 'tell me about' in command:
        person = command.replace('search for', '').replace('tell me about', '').strip()
        try:
            info = wikipedia.summary(person, 1)
            talk(info)
        except wikipedia.exceptions.DisambiguationError:
            talk("That term is too broad. Please be more specific.")
        except Exception:
            talk("I couldn’t find anything about that.")

    elif 'date' in command:
        talk("Sorry, I have a headache. Maybe another time.")

    elif 'verma' in command:
        talk("Sharda Verma is the mother of Sahil Verma and the wife of Mr. Thakur Dass Verma. She lives in Solan.")

    elif 'i love you' in command or 'love you' in command:
        talk("Aww, that's sweet, but I'm just your assistant!")

    elif 'are you single' in command:
        talk("I'm in a relationship with Wi-Fi. It's complicated.")

    elif 'joke' in command:
        joke = pyjokes.get_joke()
        talk(joke)

    elif 'shutdown' in command or 'exit' in command or 'stop' in command:
        talk("Shutting down. Goodbye!")
        sys.exit()

    else:
        talk("Sorry, I didn’t catch that. Can you say that again?")
def on_exit():
    talk("System is shutting down. Alexa signing off.")
    print("Alexa exiting...")

atexit.register(on_exit)

talk("Say 'Alexa start' to begin.")
while True:
    cmd = take_command()
    if 'start' in cmd:
        talk("Hello Sahil! I'm ready to assist you.")
        break
while True:
    run_alexa()
