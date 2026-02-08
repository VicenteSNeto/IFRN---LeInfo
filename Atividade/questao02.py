# Definição da Função---
def verificar_situacao(nota_do_aluno):
    """
    Função que recebe uma nota e retorna a situação do aluno
    substituindo o bloco de IF-ELIF-ELSE do código original.
    """
    if nota_do_aluno == 5:
        return "Você está de recuperação"
    elif nota_do_aluno == 4:
        return "Você está aprovado"
    else:
        return "Você está reprovado"

# O Programa Principal ---
num_tentativas = 10
lista = range(num_tentativas)

for tentativa in lista:
    print(f"Aluno {tentativa + 1}:")
    
    # Entrada de dados
    numero = int(input("Digite o número: "))
    
    # Chamada da função (Substituindo a lógica antiga)
    # A variável 'mensagem' recebe o retorno da função
    mensagem = verificar_situacao(numero)
    
    print(mensagem)