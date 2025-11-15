from tkinter import *
import pyautogui

tela1 = Tk()
tela1.title('Screen Shot')
tela1.geometry('500x600+700+250')
tela1.wm_resizable(width=False, height=False)

b_buscar=Button(tela1, text='Capture',command=tirar_screenshot,  font=('Stencil 15 bold'))
b_buscar.place(width=150, height=30, x=900, y=200)

tela1.mainloop()
