def eh_par(numero):
    if numero % 2 == 0:
        return "par"
    else:
        return "impar"

numero = int(input("Digite um número: "))
print(f"Este número é {eh_par(numero)}")



