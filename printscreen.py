import pyautogui
from tkinter import *

def tirar_screenshot():
    nome = entrada.get()
    imagem = pyautogui.screenshot()
    imagem.save(nome + ".png")

tela1 = Tk()
tela1.title('Screen Shot')
tela1.geometry('1050x1060+500+100')
tela1.wm_resizable(width=False, height=False)

entrada=Entry(tela1, font=('Time 15 bold'))
entrada.pack(pady=5)



b_buscar=Button(tela1, text='Capture',command=tirar_screenshot,  font=('Stencil 15 bold'))
b_buscar.place(width=150, height=30, x=800, y=200)

tela1.mainloop()