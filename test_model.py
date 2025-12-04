import requests

def ask(prompt):
    url = "http://localhost:11434/api/generate"
    data = {
        "model": "llama3.2:3b",
        "prompt": prompt,
        "stream": False
    }
    response = requests.post(url, json=data)
    return response.json()["response"]
while True:
    a=input("Enter your question: ")
    print(ask(a))
    if a.lower() in ["exit", "quit"]:
        print("Bye!")
        break