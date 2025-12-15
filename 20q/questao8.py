produto = 1
for p in range (10):
    preco = int(input("Digite um valor:"))
    produto *= preco
    p+=1
print(f"O valor total é {produto}R$")
