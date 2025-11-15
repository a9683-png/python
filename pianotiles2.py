import pyautogui
import time
pyautogui.FAILSAFE = False
pyautogui.alert('Ok para iniciar')

# Abrir Chrome e jogo (igual ao seu)
pyautogui.press('win')
time.sleep(1)
pyautogui.write('chrome')
time.sleep(1)
pyautogui.press('enter')
time.sleep(1)
pyautogui.write('https://www.jogos360.com.br/piano_tiles_2_online.html')
time.sleep(1)
pyautogui.press('enter')
time.sleep(3)

pyautogui.click(870, 532)
time.sleep(0.5)
pyautogui.click(1348, 211)
time.sleep(7)
pyautogui.click(873, 483)
time.sleep(4)

# Coordenadas das colunas
columns = [743, 833, 916, 1001]
y = 350

# Tempo para iniciar
print("Iniciando... (aperte Ctrl+C para parar)")
time.sleep(2)

# Loop principal otimizado
while True:
    screenshot = pyautogui.screenshot(region=(730, 340, 300, 20))  # captura pequena área de uma vez

    for i, x in enumerate(columns):
        px = x - 730  # coordenada relativa
        color = screenshot.getpixel((px, 10))  # lê um pixel dentro da área capturada

        if color[0] < 40 and color[1] < 40 and color[2] < 40:  # pixel preto
            pyautogui.click(x, y)
