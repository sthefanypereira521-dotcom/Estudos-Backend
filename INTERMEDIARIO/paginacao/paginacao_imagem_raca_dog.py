import requests

resposta = requests.get(
    "https://dog.ceo/api/breed/hound/images"
)

dados = resposta.json()
imagens = dados["message"]

pagina = 1
itens_por_pagina = 5

inicio = (pagina-1) * itens_por_pagina
fim = inicio + itens_por_pagina

imagens_da_pagina = imagens[inicio:fim]


for imagem in imagens_da_pagina:
    print(imagem)