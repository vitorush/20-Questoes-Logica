soma = 0
for i in range(1,5):
    nota = float(input(f"Digite a {i}º nota:"))
    soma += nota
media = soma / 4
print(f"A média das notas é {media:.2}")