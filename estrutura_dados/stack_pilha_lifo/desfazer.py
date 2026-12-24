class Editor:
    def __init__(self):
        self.texto = ""
        self.historico = []

    def escrever(self, novo):
        self.historico.append(self.texto)
        self.texto += novo

    def desfazer(self):
        if self.historico:
            self.texto = self.historico.pop()


editar = Editor()

editar.escrever("ola ")
editar.escrever("mundo, ")
editar.escrever("blz")

editar.desfazer()
print(editar.texto)

editar.desfazer()
print(editar.texto)


