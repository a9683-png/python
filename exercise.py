import pyautogui
while True:
    opc= int(input('0-sair\n1- Pegar coordenadas'))
    if opc== 1:
        print(pyautogui.position())
    else:
        break