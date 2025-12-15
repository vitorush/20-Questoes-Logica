n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
inicio = min(n1, n2)
fim = max(n1, n2)
print(f"Números ímpares entre {inicio} e {fim}:")
for i in range(inicio, fim + 1):
    if i % 2 != 0:
        print(i)