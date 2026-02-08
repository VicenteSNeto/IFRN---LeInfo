'''
Você foi contratado para desenvolver um módulo de correção para uma plataforma de provas online. 
A coordenação pedagógica solicitou que o sistema funcione em duas etapas separadas: 
primeiro, o programa deve coletar e armazenar em uma lista as respostas da prova final de todos 
os 10 alunos da turma, sem exibir o resultado imediato.
Somente após todos os dados estarem guardados, o sistema deve percorrer essa lista e gerar o 
relatório final de cada aluno. Para isso, aplique a regra específica da escola: notas iguais 
a 4 garantem a situação 'Aprovado', notas iguais a 5 levam para a 'Recuperação', e qualquer 
outro valor resulta automaticamente em 'Reprovado'. 
Escreva o código em Python que realize essa coleta em lote e a posterior classificação.
Docstring for IFRN - LeInfo.Atividade.questao01
'''
# Inicialização da lista para guardar as respostas dos alunos
respostas_alunos = [] 
num_alunos = 10

print("--- Fase 1: Coleta das Respostas ---")

# 1ª Estrutura de Repetição: Apenas para entrada de dados (INPUT)
# O range(num_alunos) garante que vamos perguntar para os 10 alunos
for i in range(num_alunos):
    print(f"Aluno {i + 1}:")
    resposta = int(input("Digite a resposta (valor da prova): "))
    
    # Aqui está o segredo: Em vez de julgar agora, guardamos na lista
    respostas_alunos.append(resposta) 

print("\n--- Fase 2: Resultados da Avaliação ---")

# 2ª Estrutura de Repetição: Processamento e Saída (OUTPUT)
# Agora percorremos a lista que acabamos de preencher
for resposta_atual in respostas_alunos:
    
    # Estrutura Condicional (IF - ELIF - ELSE)
    # A lógica permanece a mesma que você definiu
    if resposta_atual == 5:
        situacao = "Recuperação"
    elif resposta_atual == 4:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"
    
    # Dados de Saída
    print(f"Resposta: {resposta_atual} -> Situação: {situacao}")