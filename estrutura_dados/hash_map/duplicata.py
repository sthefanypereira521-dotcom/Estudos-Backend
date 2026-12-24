def tem_duplicata_sim_ou_nao(numeros):
    vistos = set()

    for numero in numeros:
        if numero in vistos:
            return True
        vistos.add(numero)

    return False


print(tem_duplicata_sim_ou_nao([1, 3, 5, 6, 8, 5, 3]))
print(tem_duplicata_sim_ou_nao([2, 4, 5, 2, 8, 5, 3]))
