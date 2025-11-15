import time
import ctypes
import random
import os

mensagens = [
    "A aceder aos teus ficheiros...",
    "A apagar sistema32...",
    "Enviado dados para a dark web...",
    "Instalando keylogger...",
    "Corrupção do disco em andamento...",
    "Auto destruição iniciada...",
]

def popup(texto):
    ctypes.windll.user32.MessageBoxW(0, texto, "Alerta do Sistema", 0x10)

print("Iniciando...")
time.sleep(2)

# Simula mensagens no terminal
for i in range(10):
    msg = random.choice(mensagens)
    print(msg)
    time.sleep(1)

# Simula "eliminação de arquivos"
for i in range(100):
    print(f"A apagar ficheiro: C:/Windows/System32/fake_file_{i}.dll")
    time.sleep(0.05)

# Popups
popup("Erro crítico detectado no sistema.")
time.sleep(1)
popup("O teu sistema foi comprometido!")
time.sleep(1)
popup("😈 Brincadeira! Isto era só um fake vírus 😄")

print("\nFim. Tudo seguro. Foi só uma simulação :)")
