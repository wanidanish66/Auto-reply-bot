import pyautogui
import openai
import pyperclip
openai.api_key = "your-api-key"


while True:
    a = pyautogui.position()
    
    print(a)
    