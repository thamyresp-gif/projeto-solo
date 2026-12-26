

num1 =  int(input("Digite o número: "))

operacao = input("Digite a operação ('+', '-','/','*'): ")

num2 = int(input("Digite outro numero: "))

resultado = 0


if operacao == "+":
    resultado = num1 + num2

elif operacao == "-":
    resultado = num1 - num2

elif operacao == "*":
    resultado = num1 * num2

elif operacao == "/":

    if num2 == 0:
        print("Não é possivel dividor por esse número!")

    else:
        resultado = num1 / num2
  
if resultado is not None:

    print(f"O resultado é: {resultado}")