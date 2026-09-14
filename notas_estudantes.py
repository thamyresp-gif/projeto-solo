
lista_notas = []

for i in range(4):
    notas = float(input("Digite a nota: "))
    lista_notas.append(notas)


def calcular_desempenho(lista_notas):
    maior = max(lista_notas)
    menor = min(lista_notas)
    calculo = sum(lista_notas) / len(lista_notas)


    if calculo >= 6: 
        situacao = "Aprovado(a)"
    else:
        situacao = "Reprovado"

    return maior, menor, calculo, situacao

maior, menor, media, situacao = calcular_desempenho(lista_notas)
print(f"O(a) estudante obteve uma média de {media}, com a sua maior nota de {maior} pontos e a menor nota de {menor} pontos e foi {situacao}")

