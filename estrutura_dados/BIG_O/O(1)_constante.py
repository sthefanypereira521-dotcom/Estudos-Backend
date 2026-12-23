def primeiro_elemento(lista):
    """Acessa diretamente o primeiro item, sem percorrer a lista."""
    return lista[0]


numeros = [10, 20, 30, 40]
print(primeiro_elemento(numeros))  # 10

# Para memorizar: O(1) faz a mesma quantidade de trabalho, mesmo com mais dados.
