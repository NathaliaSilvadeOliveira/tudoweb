# =================================================================
# Empresa: TudoWeb Marketing
# Objetivo: Coletar feedback de atendimento de 50 clientes
# Professor/Especialista: Versão Final Humanizada
# =================================================================

# Configuração da meta de entrevistas
TOTAL_ENTREVISTADOS = 50

# Inicialização dos contadores para o relatório final
total_excelente = 0
total_ruim = 0

print("="*60)
print("     BEM-VINDO AO SISTEMA DE PESQUISA DE OPINIÃO TUDOWEB")
print("="*60)
print(f"Iniciando a coleta de dados para {TOTAL_ENTREVISTADOS} atendimentos.\n")

# Estrutura de repetição FOR para os 50 entrevistados
for i in range(1, TOTAL_ENTREVISTADOS + 1):
    print(f"--- CLIENTE Nº {i} ---")
    
    # Coleta de dados com mensagens amigáveis
    nome = input("Por favor, digite o nome do cliente: ").strip()
    idade = input(f"Qual a idade do(a) {nome}? ")
    
    print(f"\nOlá {nome}, como você avalia o atendimento que recebeu hoje?")
    print("1: EXCELENTE | 2: BOM | 3: RUIM")
    
    # Validação da opinião usando estrutura de decisão
    opiniao = input("Sua resposta (1, 2 ou 3): ")

    if opiniao == "1":
        total_excelente += 1
        print(f"Obrigado {nome}! Ficamos felizes em oferecer excelência.")
    elif opiniao == "2":
        print(f"Obrigado pelo retorno {nome}. Buscaremos o 'Excelente' na próxima!")
    elif opiniao == "3":
        total_ruim += 1
        print(f"Lamentamos {nome}. Seu feedback foi anotado para melhorarmos nosso serviço.")
    else:
        print("Opção inválida. Este registro será contabilizado como neutro/não informado.")
    
    print("-" * 40) # Separador visual entre cada cliente

# --- Processamento Final e Exibição do Relatório ---
print("\n" + "="*60)
print("           RELATÓRIO CONSOLIDADO - TUDOWEB")
print("="*60)
print(f"A) Quantidade de respostas 'EXCELENTE': {total_excelente}")
print(f"B) Quantidade de respostas 'RUIM'     : {total_ruim}")
print(f"C) Total de clientes entrevistados     : {TOTAL_ENTREVISTADOS}")
print("="*60)
print("             PESQUISA FINALIZADA COM SUCESSO")
print("="*60)