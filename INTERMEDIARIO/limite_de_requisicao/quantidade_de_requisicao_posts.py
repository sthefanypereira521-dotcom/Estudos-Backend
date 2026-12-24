import requests


url = "https://jsonplaceholder.typicode.com/posts"

limite = 3 

for numero in range(limite):
    resposta = requests.get(url,timeout=10)

    if resposta.status_code == 200:
        print(f"requisicao {numero + 1}: sucesso!")
       
    else:
        print("erro na requisicao...")

   