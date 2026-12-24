import requests
import time

url = "https://jsonplaceholder.typicode.com/posts"

for numero in range(3):
    resposta = requests.get(url,timeout=10)

    if resposta.status_code == 200:
        print(f"requicao {numero +1}: sucesso!")

    time.sleep(1)    