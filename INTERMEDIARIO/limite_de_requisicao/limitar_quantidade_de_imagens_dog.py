import requests


quantidade = 3

url = f"https://dog.ceo/api/breeds/image/random/{quantidade}"

resposta = requests.get(url, timeout=10)

if resposta.status_code == 200:
    dados = resposta.json()

    for imagem in dados["message"]:
        print(imagem)
else:
    print("erro ao buscar imagens...")        