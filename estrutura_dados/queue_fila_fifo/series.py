from collections import deque

series = deque()

series.append("percy jackson: maldição do titã")
series.append("teen wolf 2T")
series.append("NCIS los angeles 4T")

while series:                   # enquanto nao estiver vazia 
    print(series[0])            # mostra primeiro da fila 
    series.popleft()            # remove o primeiro
    