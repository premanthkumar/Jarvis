import pyautogui
import webbrowser
import time
def close():
    screenWidth ,screenLength = pyautogui.size()
    currentMouseX,currentMouseY = pyautogui.position()
    pyautogui.moveTo(1888,21)
    pyautogui.click()
def openvedio(n):
    screenWidth ,screenLength = pyautogui.size()
    currentMouseX,currentMouseY = pyautogui.position()
    x = (666*n)%1080
    c = (666*n)//1080
    y = 405*(c+1)
    pyautogui.moveTo(x,y)
def search(text):
    pyautogui.moveTo(778,130)
    pyautogui.click()
    pyautogui.write(text,interval=0.25)
    pyautogui.press("enter")
def scroll():
    pyautogui.scroll(-10000)
if __name__ == "__main__":
    print(pyautogui.position())
    webbrowser.open("www.youtube.com")
    time.sleep(10)
    scroll()
