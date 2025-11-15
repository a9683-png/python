from tkinter import *
from tkinter import messagebox
import pyautogui

branco = '#ffffff'
azul = "364a85"
vermelho = '#b53128'
amarelo = '#ffef08'

tela1 =  Tk()
tela1.title('Agenda')
tela1.geometry('380x500+500+10')
tela1.wm_resizable(width=False, height=False)


lb_agenda = Label(tela1, text='Sharkcoders Python',font='Time 20 bold', bg=amarelo, fg=vermelho, anchor='w', padx=10)
lb_agenda.place(width=380, height=50, x=0, y=0)


lb_nome = Label(tela1, text='Nome', font='Time 10', anchor='W')
input_nome = Entry(tela1, font='Time 10')
input_nome.place(width=250, height=20, x=100, y=110)


lb_tel = Label(tela1, text='Mobile', font='Time 12')
lb_tel.place(width=60, height=20, x=10, y=110)
input_nome = Entry(tela1, font='Time 12')
input_nome.place(width=250, height=20, x=100, y=110)

lb_end = Label(tela1, text='Adress', font='Time 12')
lb_tel.place(width=60, height=20, x=100, y=110)
input_tel = Entry(tela1, font='Time 12')
input_tel.place(width=250, height=20, x=100, y=110)

lb_end = Label(tela1, text='Adress', font='Time 12 ')
lb_end.place(width=60, height=20, x=10, y=150)
input_end = Entry(tela1, font='Time 12')
input_end.place(width=250, height=20, x=100, y=15)

def adicionar():
    nome = input_nome.get()
    tel = input_tel.get()
    end= input_end.get()

    with open('finder.txt', 'a') as arquivo:
        arquivo.write(nome + '\n' + tel + '\n' + end + '\n')

    pyautogui.alert('Cadastro Efetuado com Suceesso!')
    input_nome.delete('0', 'end')
    input_tel.delete('0', 'end')
    input_end.delete('0', 'end')


def procurar():
    global linha
    global a_tel
    global b_end

    nome = input_nome.get()