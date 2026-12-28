livros = [] 
escolha = 0

while escolha != 4:
    print('''[1] Listar Livros
[2] Adicionar Livros
[3] Listar por Mês
[4] Sair/Resumo Anual''')
    escolha = input("Digite qual sua opção: ").strip()
    if not escolha.isdigit():
        print("Digite uma opção de 1 até 4.")
        continue
    escolha = int(escolha)
    if escolha == 1:
        if not livros:
            print("Você não possui livros adicionados")
        else:
            print("Lista de Livros")
            for i in range (len(livros)):
                livro = livros[i]
                print(f"{i+1} - {livro['titulo']} (Mês {livro['mes']}) | Resumo: {livro['resumo']}")
    elif escolha == 2:
        titulo = input("Título do livro: ").strip()

        mes = input("Mês da leitura (1 Até 12): ").strip()

        if not mes.isdigit():
            print("Mês Inválido")
            continue
        mes = int(mes)
        if not (1 <= mes <= 12):
            print("Mês Inválido")
            continue
        resumo = input("Resumo Curto: ").strip()
        livros.append({"titulo": titulo, "mes": mes, "resumo": resumo})
        print("Livro Adicionado com Sucesso!")
    elif escolha == 3:
        if not livros:
            print("Você não possui livros adicionados!")
            continue
        mes_busca = input("Qual mês deseja filtrar (1 até 12)? ").strip()
        if not mes_busca.isdigit():
            print("Mês Inválido")
            continue
        mes_busca = int(mes_busca)
        if not (1<= mes_busca <= 12):
            print("Mês Inválido")
            continue
        encontrados = 0
        for livro in livros:
            if livro["mes"] == mes_busca:
                encontrados = encontrados + 1
                print(f"{encontrados} - {livro['titulo']}  | Resumo: {livro['resumo']}")
        if encontrados == 0 :
            print(f"Nenhum livro foi registrado no mês {mes_busca}")
    else:
        if escolha != 4:
            print("Digite uma opção de 1 até 4.")

print(f"\nResumo Anual: você leu {len(livros)} livro(s).")

