

nomes = ["joão", "MaRia", "JOSÉ"]
sobrenomes = ["SILVA", "souza", "Tavares"]

nomes_completos = list(map(lambda nome, sobrenome: nome.capitalize() + " " + sobrenome.capitalize(), nomes, sobrenomes))

for nome_completo in nomes_completos:
    print(f"Nome completo: {nome_completo}")