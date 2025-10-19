def calcular_media( n1,n2,n3):
    media = (n1+n2+n3) / 3
    return media


notas = []


for x in range(1,4,1):
    nota = int(input(f"Digite a nota {x}: "))
    notas.append(nota)
    

print(f"A média das notas é {calcular_media(notas[0],notas[1],notas[2])}")