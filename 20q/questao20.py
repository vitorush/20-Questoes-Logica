quantidade = 0
soma = 0
pares = 0
maior = None
menor = None

while True:
    numero = int(input("Digite um número: "))
    
    if numero == 0:
        break
    
    quantidade += 1
    soma += numero

    if numero % 2 == 0:
        pares += 1

    if maior is None or numero > maior:
        maior = numero
    if menor is None or numero < menor:
        menor = numero

if quantidade > 0:
    print(f"Quantidade: {quantidade}")
    print(f"Média: {soma / quantidade}")
    print(f"Maior: {maior}")
    print(f"Menor: {menor}")
    print(f"Pares: {pares}")
else:
    print("Nenhum número foi digitado.")
