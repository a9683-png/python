import pyautogui
from tkinter import *
from time import sleep

tela1=Tk()
Img=PhotoImage(file='imagem.png')
tela1.title('Multi Buscador')
tela1.geometry('350x460+500+100')
tela1.wm_resizable(width=False, height=False)



l_buscador=Label(tela1,image=Img)
l_buscador.place(width=350, height=350, x=0, y=0)



input_buscar=Entry(tela1, font=('Time 15 bold'))
input_buscar.place(width=250, height=40, x=50, y=360)







def bot():
    palavra=input_buscar.get()
    pyautogui.alert('Iremos iniciar as buscas... ')
    pyautogui.press('win')
    sleep(0.5)
    pyautogui.write('Edge')
    sleep(0.5)
    pyautogui.press('enter')
    sleep(0.5)
    pyautogui.write('https://www.youtube.com/')
    sleep(2)
    pyautogui.press('enter')
    sleep(5)
    pyautogui.press(['tab','tab','tab','tab'])
    sleep(0.5)
    pyautogui.press('enter')
    sleep(0.5)
    pyautogui.write(palavra)
    sleep(3)
    pyautogui.press('enter')
    sleep(3)
    pyautogui.hotkey('ctrl','t')
    sleep(2)
    pyautogui.write('https://chatgpt.com/')
    sleep(6)
    pyautogui.press('enter')
    sleep(4)
    pyautogui.write(palavra)
    sleep(3)
    pyautogui.press('enter')
    sleep(1)
    pyautogui.hotkey('ctrl','t')
    sleep(0.5)
    pyautogui.write('https://dicionario.priberam.org/')
    sleep(0.5)
    pyautogui.write(palavra)
    sleep(0.5)
    pyautogui.press('enter')
    sleep(0.5)


b_buscar=Button(tela1, text='Buscar',command=bot,  font=('Stencil 15 bold'))
b_buscar.place(width=100, height=40, x=130, y=40)


tela1.mainloop()

