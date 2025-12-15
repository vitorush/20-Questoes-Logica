somap = 0 
somai = 0
for i in range(10):
    num= int (input(f"digite o {i+1}° numero"))
    if(num % 2 == 0):
        somap+=num
    else:
        somai+=num
print(f"as somas dos pares é:{somap}")
print(f"as somas dos impares é:{somai}")


