n = int(input("digite um valor"))
#variavel criada antes do loop
contar = 0
soma = 0
for i in range(n):
    # contar dentro do loop
    contar = contar + 2 # igual = contar += 1 Pares contar + 2
    soma = soma + i
    print(f"loop = {i}")
    print(f"contar = {contar}")
    print(f"soma = {soma}")


 