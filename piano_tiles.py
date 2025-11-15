import pyautogui
from time import sleep

pyautogui.alert('Ok para iniciar')



pyautogui.press('win')
sleep(1)

pyautogui.write('chrome')
sleep(1)

pyautogui.press('enter')
sleep(1)

pyautogui.write('https://www.jogos360.com.br/piano_tiles_2_online.html')
sleep(1)

pyautogui.press('enter')
sleep(3)

pyautogui.click(870, 532)
sleep(0.5)

pyautogui.click(1348, 211)
sleep(7)

pyautogui.click(873, 483)
sleep(4)

while True:
    if pyautogui.pixel(743, 350)[0] == 0: 
        pyautogui.click(743, 350)
        pyautogui.mouseDown()
        pyautogui.mouseUp()
    if pyautogui.pixel(833, 350)[0] == 0:
        pyautogui.click(833, 350)
        pyautogui.mouseDown()
        pyautogui.mouseUp()
    if pyautogui.pixel(916, 350)[0] == 0:
        pyautogui.click(916, 350)
        pyautogui.mouseDown()
        pyautogui.mouseUp()
    if pyautogui.pixel(1001, 350)[0] == 0:
        pyautogui.click(1001, 350)
        pyautogui.mouseDown()
        pyautogui.mouseUp()
        




