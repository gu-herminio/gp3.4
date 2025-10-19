linha = []
def linha_separadora(qtd_linhas):
    for x in range (0,qtd_linhas,1):
        linha.append("-")
    return "".join(str(y) for y in linha)


print(linha_separadora(30))
print(len(linha))
    
