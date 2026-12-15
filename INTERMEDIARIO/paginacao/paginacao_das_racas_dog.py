import requests

url = "https://dogapi.dog/api/v2/breeds"

params = {
    "page[number]": 2,
    "page[size]": 5
}

response = requests.get(url, params=params)

if response.status_code == 200:
    dados = response.json()

    for cachorro in dados["data"]:
        nome = cachorro["attributes"]["name"]
        print(nome)
else:
    print("erro na requisicao:", response.status_code)
