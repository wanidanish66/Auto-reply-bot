import pyautogui
import openai
import pyperclip
import time
openai.api_key = "your-api-key"


while True:
    a = pyautogui.position()
    
    print(a)
    