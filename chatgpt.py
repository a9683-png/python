import speech_recognition as sr
import os
import pyautogui
from time import sleep
import datetime
import pyttsx3 as tts

engine = tts.init()
rec = sr.Recognizer()
with sr.Microphone() as mic:
    rec.adjust_for_ambient_noise(mic)
    print('Fale algo agora...')
    audio = rec.listen(mic)
    texto = rec.recognize_google(audio, language='pt-BR')
    print(texto)
    if 'Como está o tempo'  in texto:
        pyautogui.alert('Clique ok para iniciar.')
        os.system ('start Chrome.exe')
        sleep(1)
        pyautogui.write('https://www.ipma.pt/pt/otempo/prev.localidade.hora/#Porto&Vila%20Nova%20de%20Gaia')
        pyautogui.press('enter')
    elif 'hora' in texto:
        hora = datetime.datetime.now().strftime('%hH:%M')
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[0].id)
        engine.say(f'São, {hora}')
        engine.runAndWait()
        
        

