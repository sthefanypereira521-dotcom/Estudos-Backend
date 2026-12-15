import requests


url = "https://dogapi.dog/api/v2/breeds"

pagina = 1
limite = 5

while True:
    params = {
        "page[number]": pagina,
        "page[size]": limite
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        print("erro na Requisicao!")
        break

    dados = response.json()

    print(f"\n---- pagina {pagina} ---")

    for cachorro in dados["data"]:
        nome = cachorro["attributes"]["name"]
        print(nome)

    proxima_pagina = dados.get("meta", {}).get("pagination", {}).get("next")

    if proxima_pagina is None:
        print("\n todas as paginas foram consultadas!")
        break

    pagina = proxima_pagina
