class Lobo:
    def __init__(self, nome):
        self.nome = nome
        self.proximo = None


peter = Lobo("peter")
scott = Lobo("scott")
lian = Lobo("lian")

peter.proximo = scott
scott.proximo = lian

atual = peter
while atual:
    print(atual.nome)
    atual = atual.proximo