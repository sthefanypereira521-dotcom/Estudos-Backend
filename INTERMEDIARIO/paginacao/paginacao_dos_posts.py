import requests

url = "https://jsonplaceholder.typicode.com/posts"
inicio = 0
por_pagina = 10

while True:
    resposta = requests.get(
        url,
        params={"_start": inicio, "_limit": por_pagina},
    )
    resposta.raise_for_status()
    posts = resposta.json()

    if not posts:
        break

    print(f"\nPágina começando no post {inicio + 1}:")
    for post in posts:
        print(post["id"], post["title"])

    inicio += por_pagina
