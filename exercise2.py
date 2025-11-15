import pyautogui
    #defenir um atraso de um segundo entre cada comando
pyautogui.PAUSE=0.5
    #passo1: mover o rato até o ícone
pyautogui.moveTo(51,533,duration=0.5)
    #passo2: clicar uma vez
pyautogui.click()
    #passo3: double click no texto para habilitar a edit do nome
pyautogui.click()
pyautogui.click()
    #passo4: Escrever o nome do ficheiro
pyautogui.typewrite("codigo.bat")
    #passo5: apertar o enter para confirmar
pyautogui.press("enter")
    #passo6: apertar o enter para abrir o arquivo
pyautogui.press("enter")
    #passo7: escrever algo dentro do arquivo
pyautogui.typewrite("ipconfig")
pyautogui.press("enter")