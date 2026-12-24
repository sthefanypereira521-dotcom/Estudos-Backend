class Lobo:
    def __init__(self, nome):
        self.nome = nome
        self.proximo = None
        self.anterior = None

peter = Lobo("peter")
scott = Lobo("scott")
lian = Lobo("lian")

peter.proximo = scott
scott.anterior = peter
scott.proximo = lian
lian.anterior = scott


print(lian.anterior.nome)
print(lian.anterior.anterior.nome)
