n1 = int
n2 = int
#Tentei declarar as variaveis como inteiras antes e não deu certo pois o input por si só é um tipo string/char . Então o int na mesma linha é necessário...
n1 = int(input("Digite o valor de n1 : "))
n2 = int(input("Digite o valor de n2 : "))
soma = n1 + n2

#print("O resultado de n1 + n2 é : ", n1 + n2) Jeito antigo sem formatação

print("A soma entre {} e {} vale {} ".format(n1, n2, soma))