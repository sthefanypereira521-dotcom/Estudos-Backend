def agrupar_anagramas(palavras):
    grupos = {}

    for palavra in palavras:
       
        chave = tuple(sorted(palavra))

        if chave not in grupos:
            grupos[chave] = []

        grupos[chave].append(palavra)

    return list(grupos.values())


palavras1 = ["amor", "ramo" , "carro", "roma", "arom", "corra"]
palavras2 = ["mauro", "rota", "oruam", "pedra", "ator", "perda"]

print(agrupar_anagramas(palavras1))

print(agrupar_anagramas(palavras2))
