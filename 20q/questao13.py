nome = input("Digite seu nome: ")
numero = int(input("Digite um número: "))

primo = True

if numero <= 1:
    primo = False
else:
    for i in range(2, numero):
        if numero % i == 0:
            primo = False
if primo:
    print(nome, "o número", numero, "é primo.")
else:
    print(nome, "o número", numero, "não é primo.")
