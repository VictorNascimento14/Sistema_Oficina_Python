#Nome: Victor josé nascimento da silva
#Universidade: Estácio
#Matricula: 202501561632
#Turma: PARADIGMAS DE LINGUAGENS DE PROGRAMAÇÃO EM PYTHON (VIV0160/13758617 / 2025.2 AO VIVO) 3009
#Tema: Gerenciamento de Oficina

veiculos = []
servicos = []
clientes = []
orcamentos = []
ultimo_id = 0


def menu_veiculos():
    """
    Menu criado exclusivamente pros veiculos para escolher uma ação
    """

    print("\n ========== Menu de veiculos ========== \n")        #exibe todas as funcionalidades do menu de veiculos
    print("1 - cadastrar veiculo")
    print("2 - listar veiculos")
    print("3 - buscar veiculo")
    print("4 - atualizar veiculos")
    print("5 - remover veiculos")
    print("6 - voltar ao menu principal")
    opcao = input("\nEscolha a opção: ")

    if opcao == "1":
        cadastrar_veiculo()
    elif opcao == "2":
        listar_veiculos()
    elif opcao == "3":
        buscar_veiculo()
    elif opcao == "4":
        atualizar_veiculo()
    elif opcao == "5":
        remover_veiculo()
    elif opcao == "6":
        main()

def menu_servicos():
    """
    Menu criado exclusivamente pros servicos para escolher uma ação
    """


    print("\n ========== Menu de servicos ========== \n")     #exibe todas as funcionalidades do menu de serviços
    print("1 - cadastrar servico")
    print("2 - listar servicos")
    print("3 - buscar servico")
    print("4 - atualizar servico")
    print("5 - remover servico")
    print("6 - voltar ao menu principal")
    opcao = input("\nEscolha a opção: ")

    if opcao == "1":
        cadastrar_servico()
    elif opcao == "2":
        listar_servicos()
    elif opcao == "3":
        buscar_servico()
    elif opcao == "4":
        atualizar_servico()
    elif opcao == "5":
        remover_servico()
    elif opcao == "6":
        main()

def menu_orcamentos():
    """
        Menu criado exclusivamente pros orçamentos da oficina
        """
    print("\n ========== Menu de orçamentos ========== \n")    #exibe todas as funcionalidades do menu de orcamentos
    print("1 - Cadastrar orçamento")
    print("2 - Listar orçamentos")
    print("3 - Buscar orçamentos")
    print("4 - Atualizar orçamentos")
    print("5 - Remover Orçamentos")
    print("6 - Voltar ao menu principal")
    opcao = input("\nEscolha a opção: ")

    if opcao == "1":
        cadastrar_orcamento()
    elif opcao == "2":
        listar_orcamentos()
    elif opcao == "3":
        buscar_orcamento()
    elif opcao == "4":
        atualizar_orcamento()
    elif opcao == "5":
        remover_orcamento()
    elif opcao == "6":
        main()
    else:
        print("\nOpção inválida!\n")

#================================================ Parte de veiculos ==========================================================================
def cadastrar_veiculo():

    """
    Solicita os dados do veículo ao usuário e cadastra na lista de veículos.
    Verifica duplicidade de placa e garante que o ano seja um número inteiro.
    """
    while True:
        veiculo = input("Digite o nome do veiculo: ").strip().lower()   #Cadastra o nome do veiculo
        if  campo_vazio(veiculo, "nome do veiculo"):
            break

    while True:
        placa = input("Digite a placa: ").strip().lower()               #Cadastra a placa do veiculo
        if not placa_erros(placa):                                      #Garante que a placa não tenha caracteres especiais, seja apenas 7 caracters e que o campo não está vazio
            continue

        if placa_consulta(placa):                                       #Verifica se a placa não vai ser duplicada
            continue
        else:
            break

    while True:
        cor = input("Digite a cor: ").strip().lower()                    #Registra a cor do veiculo
        if campo_vazio(cor, "cor"):                           #Testa se o campo tá vazio
            break

    while True:
        modelo = input("Digite o modelo do veiculo: ").strip().lower()   #Registra o modelo do veiculo por ex: sedan, hatch, sport, fire
        if campo_vazio(modelo, "modelo"):
            break

    while True:
        ano = input("Digite o ano do veiculo: ").strip()                 #registra o ano do veiculo
        if len(ano) == 4 and ano.isdigit():                              #Garante que o ano é número e apenas 4 digitos
            ano = int(ano)                                               #Transforma o ano em int
            break
        else:
            print("\n=== Erro: o campo deve conter 4 numeros. Ex 2020 ===\n")
    while True:
        cliente = input("Digite o nome do cliente: ").strip().lower()   #Registra o nome do cliente
        if campo_vazio(cliente, "cliente"):
            break
    registro = {                                                          #Monta o dicionario pra lista de veiculos
        "id": gerar_ID(),
        "veiculo": veiculo,
        "placa": placa,
        "cor" : cor,
        "modelo": modelo,
        "ano": int(ano),
        "cliente": cliente,
    }
    veiculos.append(registro)                                             #Salva na lista de veiculos
    print("\nveiculo cadastrado com sucesso!\n")
    input("\nPressione ENTER para continuar...")

def listar_veiculos():

    """
    Função que lista todos os dados dos veiculos cadastrados na oficina
    """
    if not verifica_veiculos():                                            #Verifica se tem veiculos cadastrados
        input("\nPressione ENTER para continuar...")
        return

    print("\n========== Veiculos cadastrados ==========\n")
    print("-" * 50)
    print("Quantidade total de veiculos cadastrados:", len(veiculos))       #informa a quantidade de veiculos cadastrados na lista
    print("-" * 50)
    for v in veiculos:                                                      #Entra na lista de veiculos e exibe os dados cadastrados
        print(f"ID: {v['id']}")
        print(f"veiculo: {v['veiculo']}")
        print(f"placa: {v['placa']}")
        print(f"cor: {v['cor']}")
        print(f"modelo: {v['modelo']}")
        print(f"ano: {v['ano']}")
        print(f"Cliente: {v['cliente']}")
        print("_" * 30)
    input("\nPressione ENTER para continuar...")

def buscar_veiculo():

    encontrados = []                                                        #Nova lista pra armazenar os dados encontrados

    buscar = input("Digite o nome do cliente ou a placa do veiculo: ").strip().lower()

    if not verifica_veiculos():
        return

    for v in veiculos:                                                     #faz a busca na lista de veiculos
        if buscar in v["Cliente"].lower() or buscar in v["placa"].lower():
            encontrados.append(v)                                          #adiciona os dados encontrados na lista encontrados
    if encontrados:
            print(f"\n=== {len(encontrados)} resultado encontrado ===\n")  #mostra a quantidade de encontrados através do len
            for v in encontrados:                                          #Entra na lista dos encontrados e exibe os dados
                print(f"ID: {v['id']}")
                print(f"Veículo: {v['veiculo']}")
                print(f"Placa: {v['placa']}")
                print(f"Modelo: {v['modelo']}")
                print(f"Ano: {v['ano']}")
                print(f"Cliente: {v['cliente']}")
                print("-" * 30)
    else:
            print("\nNenhum veículo encontrado com nessa busca.\n") #Mostra que os dados não foram encontrados
            input("\nPressione ENTER para continuar...")

def atualizar_veiculo():
    if not verifica_veiculos():                                      #Verifica se tem veiculos cadastrados
        return

    buscar = input("Digite a placa do veiculo: ").strip().lower()   #pede pro usuário inserir a placa

    for v in veiculos:                                              #Entra na lista veiculos e verifica se a placa inserida está cadastrada
        if v["placa"] == buscar:
            print("\n=== Veículo encontrado ===")
            print(f"ID: {v['id']}")
            print(f"Veículo: {v['veiculo']}")
            print(f"Placa: {v['placa']}")
            print(f"Cor: {v['cor']}")
            print(f"Modelo: {v['modelo']}")
            print(f"Ano: {v['ano']}")
            print(f"Cliente: {v['cliente']}")
            print("-" * 40)

            print("\nDeixe o campo vazio se não quiser alterar.")

            novo_veiculo = input("Novo nome do veículo: ").strip().lower()
            nova_cor = input("Nova cor: ").strip().lower()
            novo_modelo = input("Novo modelo: ").strip().lower()
            while True:
                novo_ano = input("Novo ano: ").strip()
                if not novo_ano:                                         # se o campo for vazio, apenas segue em frente
                    break
                elif len(novo_ano) == 4 and novo_ano.isdigit():
                    break
                else:
                    print("\n=== Erro: o campo deve conter 4 números. Ex: 2020 ===\n")
            novo_cliente = input("Novo cliente: ").strip().lower()

                                    #Atualiza a lista veiculos apenas se o campo foi preenchido
            if novo_veiculo:
                v["veiculo"] = novo_veiculo
            if nova_cor:
                v["cor"] = nova_cor
            if novo_modelo:
                v["modelo"] = novo_modelo
            if novo_ano:
                if novo_ano.isdigit():
                    v["ano"] = int(novo_ano)
                else:
                    print("Ano inválido. Mantido valor anterior.")
            if novo_cliente:
                v["cliente"] = novo_cliente

            print("\nVeículo atualizado com sucesso!\n")
            input("\nPressione ENTER para continuar...")
            return

        print("\nNenhum veículo encontrado com essa placa.\n")
        input("\nPressione ENTER para continuar...")

def remover_veiculo():
    """
    Função pra remover veiculos cadastrados na oficina
    """
    if not verifica_veiculos():                                                              #Verifica se tem algum veiculo cadastrado
        return

    placa = input("Digite a placa do veículo que deseja remover: ").strip().lower()          #Pede ao usúario pra inserir a placa que ele deseja remover

    for v in veiculos:                                                                       #entra na lista de veiculos
        if v["placa"] == placa:                                                              #Busca a placa digitada pelo usuário
            print("\n=== Veículo encontrado ===")                                            #Exibe os dados encontrados pela placa
            print(f"ID: {v['id']}")
            print(f"Veículo: {v['veiculo']}")
            print(f"Placa: {v['placa']}")
            print(f"Cor: {v['cor']}")
            print(f"Modelo: {v['modelo']}")
            print(f"Ano: {v['ano']}")
            print(f"Cliente: {v['cliente']}")
            print("-" * 40)

            confirmar = input("Deseja realmente remover este veículo? (s/n): ").strip().lower() #Pede a confirmação para remover o veiculo
            if confirmar == "s":
                veiculos.remove(v)                                                           #remove o veiculo da lista caso 's'
                print("\nVeículo removido com sucesso!\n")
                input("\nPressione ENTER para continuar...")
            else:
                print("\nRemoção cancelada.\n")                                              #Cancela a remoção caso digite qualquer outra letra que não seja "s"
                input("\nPressione ENTER para continuar...")
            return

    print("\nNenhum veículo encontrado com essa placa.\n")                                   #Printa que nenhuma placa foi encontrada se o usúario digitar errado

#=============================================== Parte de servicos =======================================================
def cadastrar_servico():
    """
    Solicita os dados do servico ao usuário e cadastra na lista de servicos.
    """
    while True:
        servico = input("Digite o nome do serviço: ").strip().lower()                       #Cadastra o nome do servico
        if campo_vazio(servico, "nome do servico"):                             #Verifica se o campo servico ficou vazio
            break

    while True:
        valor = input("Digite o valor do servico: ").strip().lower()                        #Cadastra o valor do servico
        if campo_vazio(valor, "valor"):                                          #Verifica se o campo valor ficou vazio
            break

    while True:
        tempo = input("Digite a estimativa de tempo do servico em dias: ").strip().lower()   #Registra a estimativa de tempo do servico
        if campo_vazio(tempo, "tempo"):                                           #Verifica se o campo tempo ficou vazio
            break

    registro = {                                                                             #faz o registro no dicionario de registros caso esteja tudo correto
        "id": gerar_ID(),
        "servico": servico,
        "valor": float(valor),
        "tempo": int(tempo),
    }
    servicos.append(registro)         #aplica os registros na lista de servicos
    print("\nservico cadastrado com sucesso!\n")
    input("\nPressione ENTER para continuar...")

def listar_servicos():
    """
    Função que lista todos os dados dos servicos cadastrados na oficina
    """
    if not verifica_servicos():                                                               #Verifica se tem algum servico registrado
        return

    print("\n========== Servicos cadastrados ==========\n")                                   #Exibe os Servicos registrados
    print("-" * 50)
    print("Quantidade total de servicos cadastrados:", len(servicos))                         #informa a quantidade de veiculos cadastrados na lista
    print("-" * 50)
    for v in servicos:                                                                        #Exibe os dados cadastrados na lista dos veiculos
        print(f"ID: {v['id']}")
        print(f"serviço: {v['servico']}")
        print(f"valor: R$ {v['valor']}")
        print(f"tempo: {v['tempo']} dias")
        print("_" * 30)
def buscar_servico():
    """
    Busca os servicos cadastrados na oficina
    """

    encontrados = []                                                                           # Nova lista pra armazenar os dados encontrados

    buscar = input("Digite o nome do servico ou o id: ").strip().lower()                       # Faz a busca pelo nome ou o id do servico

    if not verifica_servicos():                                                                # #Verifica se tem algum servico registrado
        return

    for v in servicos:                                                                         # faz a busca na lista de servicos
        if buscar in str(v["id"]) or buscar in v["servico"].lower():
            encontrados.append(v)                                                              # adiciona os dados encontrados na lista encontrados
    if encontrados:
        print(
            f"\n=== {len(encontrados)} resultado encontrado ===\n")                            # mostra a quantidade de encontrados através do len
        for v in encontrados:                                                                  # exibe os dados organizados dos perfis encontrados
            print(f"ID: {v['id']}")
            print(f"Servico: {v['servico']}")
            print(f"Valor: R$ {v['valor']}")
            print(f"Tempo: {v['tempo']} dias")
            print("-" * 30)
    else:
        print("\nNenhum serviço encontrado com nessa busca.\n")                                # Mostra que os dados não foram encontrados

def atualizar_servico():
    """
    Função que atualiza os servicos cadastrados na oficina
    """
    if not verifica_servicos():                                                                #Verifica se tem algum servico registrado
        return

    buscar = input("Digite o nome do serviço: ").strip().lower()                               #Solicita o nome do serviço que vai ser atualizado

    for v in servicos:                                                                         #Entra na lista de servicos
        if v["servico"] == buscar:                                                             #verifica se o input do usuário está igual ao que está na lista
            print("\n=== Servico encontrado ===")                                              #Exibe os servicos encontrados
            print(f"ID: {v['id']}")
            print(f"Servico: {v['servico']}")
            print(f"Valor: R$ {v['valor']}")
            print(f"Tempo: {v['tempo']} dias")
            print("-" * 40)

            print("\nDeixe o campo vazio se não quiser alterar.")

            novo_servico = input("Novo nome do serviço: ").strip().lower()                     #Pede ao usuário o novo nome do servico
            novo_valor = input("Novo valor: ").strip().lower()                                 #Pede ao usuário o novo valor do servico
            novo_tempo = input("Novo tempo: ").strip().lower()                                 #Pede ao usuário o novo tempo do servico

                                                                                               #Atualiza a lista veiculos apenas se o campo foi preenchido
            if novo_servico:
                v["servico"] = novo_servico
            if novo_valor:
                v["valor"] = float(novo_valor)
            if novo_tempo:
                v["tempo"] = int(novo_tempo)

            print("\nServiço atualizado com sucesso!\n")                                       #Printa que deu tudo certo na atualização
            return

        print("\nNenhum serviço encontrado.\n")                                                #Printa que nenhum servico foi encontrado



def remover_servico():
    """
    Função pra remover serviços cadastrados na oficina
    """
    if not verifica_servicos():                                                               #Verifica se tem algum servico registrado
        return

    servico = input("Digite o serviço que deseja remover: ").strip().lower()                  #Pede ao usuario o nome do servico que deseja ser removido

    for v in servicos:                                                                        #Entra na lista servicos
        if v["servico"] == servico:                                                           #Verifica se o nome está igual para prosseguir na remoção
            print("\n=== Serviço encontrado ===")
            print(f"ID: {v['id']}")
            print(f"Serviço: {v['servico']}")
            print(f"Valor: R$ {v['valor']}")
            print(f"Tempo: {v['tempo']} dias")
            print("-" * 40)

            confirmar = input("Deseja realmente remover este serviço? (s/n): ").strip().lower()#Pede uma confirmação ao usuário para remoção
            if confirmar == "s":
                servicos.remove(v)                                                             #Caso confirmado, deleta o servico da lista
                print("\nServiço removido com sucesso!\n")
                input("\nPressione ENTER para continuar...")
            else:
                print("\nRemoção cancelada.\n")                                                #Caso ele seja diferente de 's' ele cancela a remoção
                input("\nPressione ENTER para continuar...")
            return

    print("\nNenhum serviço encontrado com essa placa.\n")                                     #Printa que nenhum servico foi encontrado

#=================================== parte de orçamentos =============================================
def cadastrar_orcamento():
    """
    Função para cadastrar orcamentos
    """

    print("\n=== CADASTRAR ORÇAMENTO ===")


    placa = input("Digite a placa do veículo: ").strip().lower()                             # Buscar veículo pela placa
    veiculo_encontrado = None                                                                #Variavel pra guardar o veiculo que começa setado com none ou null

    for v in veiculos:                                                                       #entra na lista de veiculos
        if v["placa"].lower() == placa:                                                      #Verifica se tem alguma placa que corresponde ao que usuario colocou
            veiculo_encontrado = v                                                           #Caso tenha ele salva na variavel veiculo_encontrado
            break

    if veiculo_encontrado is None:                                                           #Caso não apareca a variavel continua none e exibe que o veiculo não foi encontrado
        print("\n=== Veículo não encontrado! ===")
        return


    print("\n=== Veículo encontrado ===")                                                   # Mostrar dados do veículo
    print(f"ID: {veiculo_encontrado['id']}")
    print(f"Veículo: {veiculo_encontrado['veiculo']}")
    print(f"Placa: {veiculo_encontrado['placa']}")
    print(f"Modelo: {veiculo_encontrado['modelo']}")
    print(f"Ano: {veiculo_encontrado['ano']}")
    print(f"Cliente: {veiculo_encontrado['cliente']}")
    print("-" * 40)

    confirma = input("Confirmar este veículo? (s/n): ").strip().lower()                     #Pede confirmação ao usuário se o veiculo está certo
    if confirma != "s":                                                                     #Caso ele digite algo diferente de s, ele cancela a operação
        print("\nOperação cancelada.")
        return

        #Escolher serviços
    if not servicos:                                                                        #Verifica se tem servicos cadastrados
        print("\nNenhum serviço cadastrado! Cadastre primeiro.")
        return

    servicos_escolhidos = []                                                                #Cria uma lista para os servicos escolhidos
    valor_total = 0                                                                         #Variavel para o valor total
    tempo_total = 0                                                                         #Variavel para o tempo total

    while True:                                                                             #Entra no while para a possibilidade de adicionar vários servicos
        print("\n=== Lista de Serviços Disponíveis ===")
        for s in servicos:                                                                  #entra na lista de servicos
            print(f"{s['id']} - {s['servico']} (R${s['valor']}, {s['tempo']} dias)")        #Exibe os servicos cadastrados com os dados incluindo ID que será usado para cadastrar o servico no orçamento

        escolha = input("\nDigite o ID do serviço que deseja adicionar: ").strip()          #Pede o ID do servico para que seja feito o cadastro no orcamento

        if not escolha.isdigit():                                                           #Impede que o usuario digite letras
            print("Digite apenas números válidos!")
            continue

        id_escolhido = int(escolha)                                                         #variavel para o id escolhido
        servico = None                                                                      #Variavel para o servico
        for s in servicos:                                                                  #Entra na lista de servicos
            if s["id"] == id_escolhido:                                                     #Verifica a compatilidade do ID informado com o ID que está na lista
                servico = s                                                                 #Se tu tudo estiver certo, salva o servico
                break

        if servico is None:                                                                 #Se não for compativel ele exibe que não foi encontrado
            print("Serviço não encontrado!")
            continue

        servicos_escolhidos.append(servico)                                                 #salva na lista dos servicos escolhidos
        valor_total += servico["valor"]                                                     #Faz a soma do acumulado do valor total
        tempo_total += servico["tempo"]                                                     #Faz a soma do acumulado do tempo total

        print(f"Serviço '{servico['servico']}' adicionado ao orçamento.")                   #Exibe uma mensagem de que deu certo adicionar o serviço

        mais = input("Deseja adicionar outro serviço? (s/n): ").strip().lower()             #Pergunta se quer adicionar mais servicos
        if mais != "s":
            break


    print("\n=== ORÇAMENTO FINAL ===")                                                      #Mostrar orcamento final
    print(f"Cliente: {veiculo_encontrado['cliente']}")
    print(f"Veículo: {veiculo_encontrado['veiculo']} - Placa: {veiculo_encontrado['placa']}")
    print("\nServiços escolhidos:")
    for s in servicos_escolhidos:                                                           #Entra na lista dos servicos escolhidos
        print(f"- {s['servico']} (R${s['valor']}, {s['tempo']} dias)")                      #Exibe qual o servico, o valor e o tempo de cada serviço escolhido

    print(f"\nValor total: R${valor_total}")                                                #Exibe o valor total dos servicos escolhidos
    print(f"Tempo total: {tempo_total} dias")                                               #Exibe o tempo total dos servicos escolhidos

    confirmar = input("\nConfirmar orçamento? (s/n): ").strip().lower()                     #Pede pro usuário confirmar o orçamento
    if confirmar == "s":
        orcamento = {                                                                       #Caso ele confirme o orçamento cria o dicionario para adicionar as informações
            "id": gerar_ID(),
            "placa": veiculo_encontrado["placa"],
            "cliente": veiculo_encontrado["cliente"],
            "servicos": servicos_escolhidos,
            "valor_total": valor_total,
            "tempo_total": tempo_total
            }
        orcamentos.append(orcamento)                                                        #Salva os dados na lista principal de orcamento
        print("\n=== Orçamento salvo com sucesso! ===")                                     #Exibe que deu certo salvar o orcamento
    else:
        print("\nOrçamento cancelado.")                                                     #Exibe que o orcamento foi cancelado
    input("\nPressione ENTER para continuar...")
def listar_orcamentos():
    """
    Função para listar os orçamentos cadastrados na oficina
    """
    if not orcamentos:                                                                      #Verifica se tem dados na lista de orcamentos
        print("\nNenhum orçamento cadastrado ainda...")
        return

    print("\n========== ORÇAMENTOS CADASTRADOS ==========")
    for o in orcamentos:                                                                    #Entra na lista de orcamentos com o FOR
        print(f"\nID: {o['id']}")                                                           #Exibe os orçamentos cadastrados
        print(f"Cliente: {o['cliente']}")
        print(f"Placa: {o['placa']}")
        print("\nServiços realizados:")

        for s in o["servicos"]:                                                             #Exibe os servicos, valor e tempo
            print(f"  - {s['servico']} (R${s['valor']:.2f}, {s['tempo']} dias)")

        print(f"\nValor total: R$ {o['valor_total']:.2f}")                                  #Exibe o valor total dos servicos
        print(f"Tempo total: {o['tempo_total']} dias")                                      #Exibe o tempo total dos servicos
        print("-" * 40)
    input("\nPressione ENTER para continuar...")
def buscar_orcamento():
    """
    Função que busca pela placa ou cliente orçamentos cadastrados na oficina
    """
    if not orcamentos:                                                                      #Verifica se tem orçamentos cadastrados
        print("\nNenhum orçamento cadastrado ainda...")
        return

    encontrados = []                                                                        #Nova lista pra armazenar os dados encontrados
    buscar = input("Digite a placa do veículo ou o nome do cliente: ").strip().lower()      #Pede ao usuário pra inserir o dado de cliente ou placa

    for o in orcamentos:                                                                    #Entra na lista de orcamentos e busca por placa ou cliente
        if buscar in o["placa"].lower() or buscar in o["cliente"].lower():
            encontrados.append(o)                                                           #Adiciona a lista de encontrados

    if encontrados:
        print(f"\n=== {len(encontrados)} resultado(s) encontrado(s) ===\n")
        for o in encontrados:                                                               #Entra na lista de encotrados e mostra os dados iniciais
            print(f"ID do orçamento: {o['id']}")
            print(f"Cliente: {o['cliente']}")
            print(f"Placa: {o['placa']}")
            print("\nServiços realizados:")
            for s in o["servicos"]:                                                         #Exibe os dados dos servicos incluindo tempo e valor
                print(f"  - {s['servico']} (R${s['valor']:.2f}, {s['tempo']} dias)")
            print(f"\nValor total: R$ {o['valor_total']:.2f}")
            print(f"Tempo total: {o['tempo_total']} dias")
            print("-" * 40)
    else:
        print("\nNenhum orçamento encontrado com essa busca.\n")

    input("\nPressione ENTER para continuar...")

def atualizar_orcamento():
    """
    Função que atualiza um orçamento existente, permitindo adicionar ou remover serviços.
    """
    if not orcamentos:                                                                      #Verifica se tem orçamentos cadastrados
        print("\nNenhum orçamento cadastrado ainda...")
        return

    placa = input("Digite a placa do veículo para atualizar o orçamento: ").strip().lower() #Pede o usuario pra inserir a placa que ele deseja atualizar
    encontrado = None

    for o in orcamentos:                                                                    #Entra na lista de orcamentos pra verificar se tem algum orçamento com a placa inserida
        if o["placa"].lower() == placa:
            encontrado = o
            break

    if not encontrado:                                                                      #Exibe se não tiver orçamentos com essa placa
        print("\nNenhum orçamento encontrado com essa placa.")
        return

    print(f"\nOrçamento encontrado para {encontrado['cliente']} - {encontrado['placa']}")   #Chama a variável "encontrado"pra exibir que o orçamento foi encontrado
    print("Serviços atuais:")
    for s in encontrado["servicos"]:                                                        #Exibe os dados do orçamento
        print(f"  - {s['servico']} (R${s['valor']:.2f}, {s['tempo']} dias)")

    print("\nO que deseja fazer?")
    print("1 - Adicionar serviço")
    print("2 - Remover serviço")
    print("3 - Volte para o menu")
    opcao = input("Escolha uma opção: ")                                                     #Pede ao usuario para escolher oque deseja fazer

    if opcao == "1":
        if not servicos:                                                                     #Verifica se tem servicos cadastrados
            print("\nNenhum serviço disponível para adicionar.")
            return

        print("\nServiços disponíveis:")                                                     #Exibe os Serviços disponiveis
        for i, s in enumerate(servicos, start=1):                                            #Utilização o enumerate pra percorrer a lista e setar o start pra começar no 1
            print(f"{i}. {s['servico']} (R${s['valor']:.2f}, {s['tempo']} dias)")

        escolha = input("Digite o número do serviço que deseja adicionar: ")
        if not escolha.isdigit() or int(escolha) < 1 or int(escolha) > len(servicos):        #Garantia de que a opção escolhida seja número, que não seja abaixo de 1 e que não passe do último servico da lista
            print("\nOpção inválida.")
            return

        servico_escolhido = servicos[int(escolha) - 1].copy()                                #ajusta o número digitado pro índice correto da lista por ter começado com Start=1
        encontrado["servicos"].append(servico_escolhido)                                     #Adiciona o serviço escolhido no dicionario do cliente
        print(f"\nServiço '{servico_escolhido['servico']}' adicionado com sucesso!")


    elif opcao == "2":
        if not encontrado["servicos"]:                                                       #Verifica se tem orçamentos cadastrados
            print("\nEsse orçamento não possui serviços cadastrados.")
            return
        print("\nServiços no orçamento:")

        for i, s in enumerate(encontrado["servicos"], start=1):                     #Exibe os servicos encontrados
            print(f"{i}. {s['servico']} (R${s['valor']:.2f}, {s['tempo']} dias)")

        escolha = input("Digite o número do serviço que deseja remover: ")        #Solicita ao usuario qual servico ele quer remover do orçamento

        if not escolha.isdigit():
            print("\nOpção inválida.")

            return

        indice = int(escolha)-1                                                  #Utilizei o -1 por conta do Start no for ser 1

        if indice < 0 or indice >= len(encontrado["servicos"]):                    #Evita do usuario escolher abaixo de 0 ou mais do que numero de servicos total
            print("\nOpção invalida. Escolha um serviço válido.")
            return

        servico_remover = encontrado["servicos"][indice]

        confirmar = input(f"Tem certeza que deseja remover '{servico_remover['servico']}'? (s/n): ").strip().lower()  #Pede confirmação para remover o servico

        if confirmar == "s":
            removido = encontrado["servicos"].pop(indice)                          #Remove o servico com o pop
            print(f"\nServiço '{removido['servico']}' removido com sucesso!")
        else:
            print("\nRemoção cancelada.")

        input("\nPressione ENTER para continuar...")

    elif opcao == "3":
        menu_orcamentos()
    else:
        print("\nOpção inválida.")
        return
    encontrado["valor_total"] = sum(s["valor"] for s in encontrado["servicos"])                 # Atualiza valor e tempo total
    encontrado["tempo_total"] = sum(s["tempo"] for s in encontrado["servicos"])

    print("\nOrçamento atualizado com sucesso!")
    print(f"Novo valor total: R${encontrado['valor_total']:.2f}")
    print(f"Novo tempo total: {encontrado['tempo_total']} dias\n")
def remover_orcamento():
    """
    Função que remove completamente um orçamento cadastrado
    """
    if not orcamentos:                                                        #Verifica se tem orcamentos cadastrados
        print("\nNenhum orçamento cadastrado ainda...")
        return

    placa = input("Digite a placa do veículo do orçamento que deseja remover: ").strip().lower()   #pede pro usuario digitar a placa que deseja remover
    encontrado = None

    for o in orcamentos:                                                     #Entra na lista de orcamentos e verifica se existe orcamentos com a placa inserida
        if o["placa"].lower() == placa:
            encontrado = o
            break

    if not encontrado:                                                      #Exibe que não tem orcamentos cadastrados com a placa inserida
        print("\nNenhum orçamento encontrado com essa placa.")
        return

    print(f"\nOrçamento encontrado para {encontrado['cliente']} - {encontrado['placa']}")  #Exibe o orçamento cadastrado com a placa
    confirmar = input("Tem certeza que deseja remover este orçamento? (s/n): ").strip().lower()   #Pede a confirmação para remoção

    if confirmar == "s":
        orcamentos.remove(encontrado)                                         #Remove o orcamento da lista
        print("\nOrçamento removido com sucesso!\n")
    else:
        print("\nRemoção cancelada.\n")
#================================== Funções complementares =========================================
def verifica_veiculos():
    """
    Função pra testar se existe dados na lista veiculos
    """
    if not veiculos:                                                                   #Verifica se tem algum veiculo cadastrado utilizando o IF NOT para saber se tem dado na lista
        print("\nNenhum veiculo cadastrado ainda...")
        return False
    return True

def verifica_servicos():
    """
    Função pra testar se existe dados na lista servicos
    """
    if not servicos:                                                                 #Verifica se tem algum servico cadastrado utilizando o IF NOT para saber se tem dado na lista
        print("\nNenhum serviço cadastrado ainda...")
        return False
    return True

def placa_erros(placa):
    """
    Funcao para auxiliar nos testes de erros com as placas
    """
    if not placa:                                                                   # Verifica se o campo placa tá vazio
        print("\n=== Erro: a placa não pode ficar vazia! ===\n")
        return False
    if not placa.isalnum():                                                         #impede caracteres especiais e espaços
        print("\nErro: a placa deve conter apenas letras e números!\n")
        return False
    if len(placa) != 7:                                                             #Impede que a placa seja menos ou mais de 7 caracteres
        print("\n=== Erro: a placa deve conter exatamente 7 caracteres (ex: abc1234) ===\n")
        return False
    return True
def ano_erros(ano):
    """
    Funcao para auxiliar nos testes de erros com os anos
    """
    if len(ano) == 4 and ano.isdigit():                                            #Faz com que o ano só possa ser numeros e 4 números por ex 2010
        ano = int(ano)
        return True
    else:
        print("\n=== Erro: o campo deve conter 4 numeros. Ex 2020 ===\n")

def placa_consulta(placa):
    """
    Função para auxiliar nas consultas com os placas
    """

    if any(p["placa"] == placa for p in                                           #Utilizando o any(se tiver um dado True o any aciona) para consultar no dicionario se vai haver duplicidade de placas
           veiculos):
        print("\n=== Erro: essa placa já está cadastrada! Digite outra. ===\n")

def campo_vazio(valor, nome_campo):
    """
    Função para auxiliar nos campos vazios
    """
    if not valor:                                                                #Testa se o campo tá vazio
        print(f"\n=== Erro: o campo {nome_campo} não pode ser vazio! ===\n")
        return False
    return True
def gerar_ID():

    """
    Gera o ID único de cada cadastro
    """

    global ultimo_id                                                           #puxa a variavel que criei no inicio do código
    ultimo_id = ultimo_id + 1                                                  #Adiciona mais 1 ao numero de ID
    return ultimo_id

#========================================= MAIN =================================================

def main():
    """
    MAIN onde roda todo o meu programa
    """

    print("========== Bem Vindo ao sistema de gerenciamento de oficinas ==========")
    while True:
        print("\n ========== Menu ========== \n")
        print("1 - veiculos\n""2 - servicos\n""3 - orçamentos\n""4 - sair do programa")      #Exibe o menu inicial
        opcao = input("escolha uma opção: ")                                                 #Pede ao usuario pra selecionar o prox menu desejado

        if opcao == "1":                                                                     #Direciona o usuario pro menu de veiculos
            menu_veiculos()
        elif opcao == "2":                                                                   #Direciona o usuario pro menu de servicos
            menu_servicos()
        elif opcao == "3":                                                                   #Direciona o usuario pro menu de orcamentos
            menu_orcamentos()
        elif opcao == "4":                                                                   #Encerra o programa
            break
        else:
            print("\nOpção invalida! \n")

main()               #Chama a Main pra rodar o programa

