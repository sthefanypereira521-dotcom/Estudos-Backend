from collections import deque

filmes = deque()

filmes.append("jogos vorazes: em chamas")
filmes.append("amor a primeira vista")
filmes.append("descendentes: 1")

while filmes:
    print(filmes[0])
    filmes.popleft()
