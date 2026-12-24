tabela_hash = {}

tabela_hash["bruno"] = "231"
tabela_hash["maria"] = "012"
tabela_hash["ana"] = "123"
tabela_hash["carol"] = "456"
tabela_hash["beatriz"] = "789"



print(tabela_hash)

print()
print("telefone de bruno:", tabela_hash["bruno"])
print("telefone de carol:", tabela_hash["carol"])

print()
del tabela_hash["carol"]

print(tabela_hash)
