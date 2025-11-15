import pyttsx3 as tts
engine = tts.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.say('Bonjour, je me appele Dario et je ne suis pas francais')
engine.runAndWait()