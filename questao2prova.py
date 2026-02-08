#media_idades

soma = 0
contar = 0
while True:

    numero  = int(input("Valor"))
    if numero < 0:
        if contar == 0:
            print("IMPOSSÍVEL CALCULAR")
        break
    else:
        soma = soma + numero
        contar = contar + 1

        if contar > 0:
            media = soma/contar
            print(f"MEDIA = {media}")


