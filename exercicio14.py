def listar_pares_ate(limite):
    lista_numeros = []
    for numero in range(0,limite+1,2):
        lista_numeros.append(numero)
        
    return lista_numeros


limite = int(input("Digite um número: "))
print(listar_pares_ate(limite))