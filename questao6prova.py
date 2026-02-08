# combustivel

valorDigitado = ""
cnt_alcool = 0
cnt_gasolina = 0
cnt_diesel = 0
while valorDigitado != "4":
 valorDigitado = input("Informe um codigo (1,2,3,4)")
 if valorDigitado == "1":
  cnt_alcool += 1
 elif valorDigitado == "2":
  cnt_gasolina += 1
 elif valorDigitado == "3":
  cnt_diesel += 1
print("MUITO OBRIGADO")
print(f"Alcool: {cnt_alcool}")
print(f"Gasolina: {cnt_gasolina}")
print(f"Diesel: {cnt_diesel}")
