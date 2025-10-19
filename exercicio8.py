def maior_entre_dois(num1,num2):
    if num1 > num2:
        return f"{num1} é maior que {num2}"
    else:
        return f"{num2} é maior que {num1}"


num1 = input("Digite o primeiro número: ")
num2 = input("Digite o segundo número: ")

print(maior_entre_dois(num1,num2))
