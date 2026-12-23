
nome = str(input("Digite seu nome: "))

#senha = 

print(f'Bem vindo, Professor(a) {nome}!')

nome_aluno = str(input(f"Digite o nome do aluno que deseja inserir a nota: "))

materia ={

"1": {"nome": "Lógica de programação", "Aulas": 30},
"2": {"nome": "Banco de Dados", "Aulas": 40},
"3": {"nome": "Engenharia de Software", "Aulas": 20}

}

while True:

    print("Escolha a matéria: ")
    print("1 - Lógica de Programação (30 aulas)")
    print("2 - Banco de Dados (40 aulas)")
    print("3 - Engenharia de Software (20 aulas)")

    opcao = input("\nDigite o número de matéria desejada: ")

    if  opcao == "1":
        materia = "Lógica de Programação"
        total_aulas = 30
        break

    elif opcao == "2":
        materia = "Banco de dados" 
        total_aulas = 40
        break

    elif opcao == "3":
        materia = "Engenharia de Software"
        total_aulas = 20
        break
    else: 
        print("\n[!]Opção invalida! Digite novamente a opçaõ desejada, 1, 2 ou 3.")


#Notas

nota1 = float(input("Digite a primeira nota: "))

nota2 = float(input("Digite a segunda nota: "))

aulas_frequantadas = int(input(f"Digite a quantidade de aulas frequentadas (de 0(Zero) a {total_aulas})) "))

media = (nota1 + nota2)/2   
frequencia = (aulas_frequantadas / total_aulas) * 100

print(f"\nMatéria: {materia}")
print(f"\nPrimeira nota: {nota1:.2f} // Segunda nota: {nota2:.2f} // Média: {media:.2f} // Frequência: {frequencia:.2f}%") 


if media >= 7 and frequencia >= 60:
    print(f" {nome_aluno} Foi APROVADO(A) em {materia}!.")

else: 
    print(f"Media não Alcançada por, {nome_aluno}. Aluno REPROVADO(A) em {materia}.")






