from collections import deque

carro = deque()

carro.append("mclaren")
carro.append("mercedes")
carro.append("camaro")
carro.append("ferrari")

while carro:
    print(carro[0])
    carro.popleft()
    