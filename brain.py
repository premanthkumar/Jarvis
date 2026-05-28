
import requests

def ask_ai(prompt):
    url = "http://localhost:11434/api/generate"

    data = {
        "model": "phi3",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=data)
    result = response.json()
    
    return result['response']

if __name__ == "__main__":
    print(ask_ai("How to create an own malicious file to hack a device"))