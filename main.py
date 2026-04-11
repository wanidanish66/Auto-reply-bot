import pyautogui
import openai

openai.api_key = "your-api-key"


while True:
    a = pyautogui.position()
    
    print(a)
    