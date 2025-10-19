def calcular_fatorial(n):
    lista_fatorial = []
    fatorial = 1
    for x in range(n,0,-1):
        fatorial *= x
        lista_fatorial.append(x)
    
    print(" x ".join(map(str,lista_fatorial)))
    return f"Resultado do fatorial: {fatorial}"


n = int(input("Digite um número para descobrir o resultado do fatorial: "))
print(calcular_fatorial(n))

