#1 - Funções matemáticas
#Cada função faz a conta e manda de volta o valor (return)

def adicionar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    #Divisão por zero - dá erro
    if b == 0:
        return "Erro: Não é possível dividir por zero!"
    return a / b

#2 - A principal função
def calculadora():
    print("Calculadora Simples")
    print("1. Soma")
    print("2. Subtração")
    print("3. Multiplicação")
    print("4. Divisão")
    print("0. Sair")

    #Laço para a calculadora rodar até a pessoa escolher sair
    while True:
        opcao = input("\nEscolha a operação (1/2/3/4 ou 0 para sair): ")

        #Se a pessoa digitar 0, o programa para com o break
        if opcao == '0':
            print("Encerrada a calculadora. Até mais!")
            break
        
        #Verifica se a opção digitada é válida (se está na lista de opções)
        if opcao in ['1', '2', '3', '4']:
            try:
                #Entrada inválida (texto no lugar de número)
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))

                #Estrutura de decisão para chamar a função certa
                if opcao == '1':
                    resultado = adicionar(num1, num2)
                elif opcao == '2':
                    resultado = subtrair(num1, num2)
                elif opcao == '3':
                    resultado = multiplicar(num1, num2)
                elif opcao == '4':
                    resultado = dividir(num1, num2)
                
                print(f"Resultado: {resultado}")

            except ValueError:
                #Se o aluno digitar uma letra (ex: 'c'), vem para aqui
                print("Erro: Você digitou um texto. Por favor, digite apenas números.")
        else:
            print("Opção inválida. Tente novamente.")

#3 - Executar o programa
#Chamamos a função principal para começar
calculadora()