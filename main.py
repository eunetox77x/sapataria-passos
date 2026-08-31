import database
from modulos import lista_cadastros, fila_producao, pilha_status


def exibir_menu():
    print("\n" + "=" * 30)
    print("👟 SISTEMA PASSOS - SAPATARIA")
    print("=" * 30)
    print("1. Cadastrar Novo Cliente")
    print("2. Criar Ordem de Serviço (OS)")
    print("3. Aprovar Orçamento (Entrar na Fila FIFO)")
    print("4. Puxar Serviço da Fila (Sapateiro)")
    print("5. Desfazer Último Status (LIFO)")
    print("0. Sair do Sistema")
    print("=" * 30)
    return input("Escolha uma opção: ")


def executar_sistema():
    # Inicializa o banco (se já existir, ele apenas conecta)
    database.inicializar_banco()

    # Criando os cadastros base automaticamente para facilitar os testes
    sapateiro_id = lista_cadastros.cadastrar_sapateiro("Carlos Mota", "71988888888")
    servico_id = lista_cadastros.cadastrar_servico("Troca de Solado", 120.00)

    while True:
        opcao = exibir_menu()

        if opcao == '1':
            nome = input("Nome do cliente: ")
            tel = input("Telefone: ")
            end = input("Endereço: ")
            cid = lista_cadastros.cadastrar_cliente(nome, tel, end)
            print(f"✅ Cliente '{nome}' cadastrado com Sucesso! (ID: {cid})")

        elif opcao == '2':
            cid = int(input("ID do Cliente: "))
            desc = input("Descrição do Calçado: ")
            defeito = input("Defeito relatado: ")

            os_id = lista_cadastros.criar_ordem_servico(cid, sapateiro_id, servico_id, desc, defeito)
            pilha_status.atualizar_status(os_id, "recebido")
            print(f"✅ Ordem de Serviço #{os_id} criada e registrada como 'recebido'!")

        elif opcao == '3':
            os_id = int(input("Número da OS para aprovar: "))
            valor = float(input("Valor final do orçamento (Ex: 150.00): "))

            fila_producao.aprovar_orcamento(os_id, valor)
            pilha_status.atualizar_status(os_id, "aprovado")
            print(f"✅ Orçamento da OS #{os_id} aprovado! Calçado entrou na Fila de Produção.")

        elif opcao == '4':
            fila = fila_producao.carregar_fila()
            pedido = fila_producao.iniciar_conserto(fila)

            if pedido:
                os_id = pedido[0]
                pilha_status.atualizar_status(os_id, "em conserto")
                print(f"🛠️ OS #{os_id} retirada da frente da Fila! Status atualizado para 'em conserto'.")
            else:
                print("⚠️ A fila de produção está vazia. Nenhum calçado aguardando conserto.")

        elif opcao == '5':
            os_id = int(input("Número da OS para corrigir o status: "))
            pilha_status.desfazer_ultimo_status(os_id)
            novo_status = pilha_status.consultar_status_atual(os_id)
            print(f"⏪ Última alteração desfeita. O status da OS #{os_id} voltou para: '{novo_status}'.")

        elif opcao == '0':
            print("Encerrando o sistema... Até logo!")
            break

        else:
            print("❌ Opção inválida. Tente novamente.")


if __name__ == '__main__':
    executar_sistema()