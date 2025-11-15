import pyautogui
from time import sleep

pyautogui.press("win")
sleep(1)

pyautogui.write('Notepad')
sleep(1)

pyautogui.press('enter')
sleep(1)
pyautogui.write('ola, eu sou o miguel campelo e gosto de jogar muitos jogos, especialmente hollow knight, o meu jogo favorito, nesse mesmo jogo ja completei duas vezes e agora estou a tentar completar o hollow knight silksong, um tipo de dlc, que ja era para ter lancado a 7 anos atras.')
sleep(0.5)
pyautogui.click(403, 247, duration=1)
sleep(0.5)
pyautogui.click(423, 305, duration=1)
sleep(0.5)
pyautogui.moveTo(392, 486, duration=1)
sleep(0.5)

pyautogui.write('centaur')
sleep(0.5)
pyautogui.click(566, 478, duration=1)
sleep(0.5)
pyautogui.write('Negrito')
sleep(0.5)

pyautogui.click(699, 488, duration=1)
sleep(0.5)
pyautogui.write('14')
sleep(0.5)
pyautogui.press('enter')
sleep(1)
pyautogui.hotkey('ctrl','shift','s')
pyautogui.write('miguelgostos2.txt')
pyautogui.click(988, 824, duration=2)



