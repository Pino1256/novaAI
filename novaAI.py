import speech_recognition as sr
import pyttsx3

r = sr.Recognizer() # contiene quello che fa ascoltare e riconoscere voce

# la sua voce
engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.setProperty('volume', 1)

voci = engine.getProperty('voices')
engine.setProperty('voice', voci[0].id)

engine.say("ciao come posso aiutarti?")
engine.runAndWait()

# ascolta il microfono
with sr.Microphone() as mic:
    r.adjust_for_ambient_noise(mic, duration = 1)
    print("in ascolto")
    audio = r.listen(mic)
    testo = r.recognize_google(audio, language = "it-IT")
    print(f"hai detto: {testo}")
