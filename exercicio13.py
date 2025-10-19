def contar_vogais(texto):
    cont_vogal = 0
    texto = texto.lower()
    vogais = "aeiouáéíóú"

    for letra in texto:
        if letra in vogais:
            cont_vogal +=1
    
    return cont_vogal


texto = input("Digite um texto: ")
print(contar_vogais(texto))
