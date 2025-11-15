import pyautogui
from time import sleep

pyautogui.press("win")
sleep(1)

pyautogui.write('paint')

pyautogui.press('enter')

pyautogui.click(588,80, duration=1)
pyautogui.click(96,264, duration=1)
pyautogui.mouseDown()
pyautogui.moveTo(1057,761, duration=1)
pyautogui.mouseUp()
pyautogui.click(383,90, duration=1)
pyautogui.click(390,481, duration=1)
pyautogui.hotkey('ctrl','g')
pyautogui.write('exercico retangulo')
pyautogui.click(690, 412, duration=1)
pyautogui.click(1351, 733, duration=1)
pyautogui.click(1021, 527, duration=1)
sleep(1)