def two_sum(numeros, alvo):
    posicao_por_numero = {}

    for indice, numero in enumerate(numeros):
        falta = alvo - numero

        if falta in posicao_por_numero:
            return [posicao_por_numero[falta], indice]

        posicao_por_numero[numero] = indice

    return []

numeros = [2, 7, 11, 15]
alvo = 9
indices = two_sum(numeros, alvo)

print("Indices encontrados:", indices)

if indices:
    indice1, indice2 = indices
    numero1 = numeros[indice1]
    numero2 = numeros[indice2]
    print(f"Numeros encontrados: {numero1} + {numero2} = {alvo}")
