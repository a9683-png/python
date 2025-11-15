import pyautogui
import time

# Configurações
delay = 0.1  # Tempo entre cliques (em segundos)
quantidade = 100  # Número de cliques

print("O Auto Clicker vai começar em 5 segundos. Vá para onde quer clicar.")
time.sleep(5)

for i in range(quantidade):
    pyautogui.click()
    time.sleep(delay)

print("Auto clicker finalizado.")