""" Imaginem que funções são experts disponíveis em uma equipe. 
Temos um mestre só em somar, outro só em dividir, assim por diante. 
O gerente (que inicia a calculadora) é o programa principal, ele não faz a conta, 
ele apenas pede para o expert fazer e entregar o resultado """

# Funções: Os "experts" da calculadora
# Cada função realizará apenas UMA tarefa específica.

def somar(a, b):
    return a + b
  # teste 
def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Erro! Não é possível dividir por zero."
    else:
        return a / b

# Inicilização da calculadora pelo "Gerente" que controla tudo
def iniciar_calculadora():
    
    # Estruturas de repetição, elas mantém o fluxo do programa
    while True:
        print("_Menu Principal_")
        print("1: Soma")
        print("2: Subtração")
        print("3: Multiplicação")
        print("4: Divisão")
        print("0: Sair")

        # Variável para guardar a escolha do usuário
        opcao = input("Escolha uma opção: ")

        # Estrutura condicional que decide quando parar e sair do programa
        if opcao == '0':
            print("Fechando a calculadora. Até a próxima!")
            break # Quebra o loop e sai do programa
        
        # Verifica se a opção é válida antes de pedir números
        if opcao in ('1', '2', '3', '4'):
            
            # Tratamento de erro simples para garantir que os usuários digitem números
            try:
                # As variáveis num guardam os números digitados
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
            except ValueError:
                print("Erro: Você precisa digitar apenas números válidos!")
                continue # Volta para o início do loop

            # Estrutura de escolha e decisão, aciona a função correta
            if opcao == '1':
                resultado = somar(num1, num2)
            elif opcao == '2':
                resultado = subtrair(num1, num2)
            elif opcao == '3':
                resultado = multiplicar(num1, num2)
            elif opcao == '4':
                resultado = dividir(num1, num2)

            print(f"Resultado: {resultado}")

        else:
            print("Opção inválida. Tente novamente.")

# Execução do programa
# Aqui é onde "apertamos o botão ligar"
iniciar_calculadora()