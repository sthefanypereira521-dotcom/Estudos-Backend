def parenteses_validos(texto):
    pilha = []
    par_abertura = {
        ")": "(",
        "]": "[",
        "}": "{",
    }

    for caractere in texto:
        if caractere in "([{":
            pilha.append(caractere)

        elif caractere in ")]}":
            if not pilha:
                return False

            abertura = pilha.pop()

            if abertura != par_abertura[caractere]:
                return False

    return len(pilha) == 0


print(parenteses_validos("([])"))  # True
print(parenteses_validos("([)]"))  # False
