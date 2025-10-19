def classificar_idade(idade):
    if idade < 12:
        return "Criança"
    elif idade >= 13 and idade <=17:
        return "Adolescente"
    else:
        return "Adulto"
    

idade = int(input("Digite sua idade: "))
print(classificar_idade(idade))