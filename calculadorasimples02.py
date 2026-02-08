# CALCULADORA SIMPLES - Versão Educacional
# Demonstra: funções, variáveis, operadores e estruturas de controle

# ========== FUNÇÕES ==========
# Funções são blocos de código reutilizáveis que executam tarefas específicas

def exibir_menu():
    """Função que mostra o menu de opções para o usuário"""
    print("\n=== CALCULADORA SIMPLES ===")
    print("1 - Soma")
    print("2 - Multiplicação")
    print("3 - Subtração")
    print("4 - Divisão")
    print("0 - Sair")


def somar(numero1, numero2):
    """Função que recebe dois números e retorna a soma"""
    resultado = numero1 + numero2  # Operador de adição (+)
    return resultado


def multiplicar(numero1, numero2):
    """Função que recebe dois números e retorna a multiplicação"""
    resultado = numero1 * numero2  # Operador de multiplicação (*)
    return resultado


def subtrair(numero1, numero2):
    """Função que recebe dois números e retorna a subtração"""
    resultado = numero1 - numero2  # Operador de subtração (-)
    return resultado


def dividir(numero1, numero2):
    """Função que recebe dois números e retorna a divisão"""
    # Estrutura de controle IF - verifica uma condição
    if numero2 == 0:  # Operador de comparação (==) verifica igualdade
        return None  # Retorna "nada" quando há erro
    else:
        resultado = numero1 / numero2  # Operador de divisão (/)
        return resultado


def obter_numeros():
    """Função que pede e retorna dois números do usuário"""
    # Variáveis: espaços na memória que guardam valores
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    return num1, num2  # Retorna os dois valores


# ========== PROGRAMA PRINCIPAL ==========

def calculadora():
    """Função principal que executa a calculadora"""
    
    # Estrutura de controle WHILE - repete enquanto a condição for verdadeira
    continuar = True  # Variável do tipo booleano (True/False)
    
    while continuar:  # Enquanto continuar for True, repete
        
        # Chama a função que exibe o menu
        exibir_menu()
        
        # Variável que guarda a escolha do usuário
        opcao = input("\nEscolha uma operação: ")
        
        # Estrutura de controle IF-ELIF-ELSE - toma decisões
        
        if opcao == "0":  # Se o usuário escolheu sair
            print("Encerrando a calculadora. Até logo!")
            continuar = False  # Muda a variável para False, encerrando o loop
        
        elif opcao == "1":  # Se escolheu soma
            num1, num2 = obter_numeros()  # Chama função e guarda os valores
            resultado = somar(num1, num2)  # Chama a função somar
            print(f"\nResultado: {num1} + {num2} = {resultado}")
        
        elif opcao == "2":  # Se escolheu multiplicação
            num1, num2 = obter_numeros()
            resultado = multiplicar(num1, num2)
            print(f"\nResultado: {num1} × {num2} = {resultado}")
        
        elif opcao == "3":  # Se escolheu subtração
            num1, num2 = obter_numeros()
            resultado = subtrair(num1, num2)
            print(f"\nResultado: {num1} - {num2} = {resultado}")
        
        elif opcao == "4":  # Se escolheu divisão
            num1, num2 = obter_numeros()
            resultado = dividir(num1, num2)
            
            # Verifica se houve erro na divisão
            if resultado is None:  # Operador 'is' verifica identidade
                print("\n❌ Erro! Não é possível dividir por zero.")
            else:
                print(f"\nResultado: {num1} ÷ {num2} = {resultado}")
        
        else:  # Se digitou algo diferente de 0, 1, 2, 3 ou 4
            print("\n⚠️ Opção inválida! Escolha um número de 0 a 4.")


# ========== EXECUÇÃO DO PROGRAMA ==========
# Esta parte inicia o programa quando o arquivo é executado
calculadora()  # Chama a função principal


# ========== RESUMO DOS CONCEITOS ==========
"""
1. VARIÁVEIS: espaços para guardar dados
   - opcao, num1, num2, resultado, continuar

2. OPERADORES:
   - Aritméticos: +, -, *, /
   - Comparação: ==, !=
   - Lógicos: and, or, not

3. ESTRUTURAS DE CONTROLE:
   - IF/ELIF/ELSE: toma decisões
   - WHILE: repete enquanto condição for verdadeira

4. FUNÇÕES: blocos reutilizáveis de código
   - def nome_funcao(): define uma função
   - return: devolve um valor
   - Parâmetros: valores que a função recebe
"""