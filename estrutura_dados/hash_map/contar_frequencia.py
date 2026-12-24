def contar_frequencia(lista):
    contagem = {}
    for item in lista:
        contagem[item] = contagem.get(item, 0) + 1
    return contagem

lista1 = [2, 4, 6, 8]

lista2 = [2, 7, 9, 2, 0, 7, 4, 9]


print(contar_frequencia(lista1))
print()

print(contar_frequencia(lista2))
print()
