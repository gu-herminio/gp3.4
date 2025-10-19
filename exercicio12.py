def gerar_tabuada(numero):
    resultado_final = ""
    for x in range(0,11,1):
        resultado = numero * x
        resultado_final+= f"{numero} X {x} = {resultado} \n"
    
    return resultado_final

numero = int(input("Digite um número: "))
print(gerar_tabuada(numero))