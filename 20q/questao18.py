def operation(a, b, ask):
    if ask == 1:
        return a + b
    elif ask == 2:
        return a - b
    elif ask == 3:
        return a * b
    elif ask == 4:
        return a / b


ask = int(input("O que você deseja fazer?\n1 - Somar\n2 - Subtrair\n3 - Multiplicar\n4 - Dividir: "))

while ask != 0 and ask <5:
    firstValue = float(input("Digite o primeiro valor: "))
    secondValue = float(input("Digite o segundo valor: "))

    result = operation(firstValue, secondValue, ask)
    print("Resultado:", result)

    ask = int(input("O que você deseja fazer?\n1 - Somar\n2 - Subtrair\n3 - Multiplicar\n4 - Dividir\n0 - Sair\n "))
