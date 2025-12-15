soma=0
contar=0
while(True):
	idade= int (input("digite a idade "))
	if (idade==0):
		break
	soma+=idade
	contar+=1
	media=soma/contar
if (contar>0 ):
	print("sua media de idades é:", media)
else:
	print("digite outro numero")