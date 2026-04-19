import sqlite3

def resumo_por_cliente(cursor):
    cursor.execute("""
    SELECT clientes.nome,
           SUM(transacoes.valor) AS total_transacoes,
        
           COUNT(transacoes.id_transacao) AS qtd_transacoes
    FROM clientes
    JOIN contas ON clientes.id_cliente = contas.id_cliente
    JOIN transacoes ON contas.id_conta = transacoes.id_conta
    GROUP BY clientes.nome
    """)
    for row in cursor.fetchall():
        print(row)

def ranking_saldo(cursor):
    cursor.execute("""
    SELECT clientes.nome, contas.saldo
    FROM clientes
    JOIN contas ON clientes.id_cliente = contas.id_cliente
    ORDER BY contas.saldo DESC
    """)
    for row in cursor.fetchall():
        print(row)

def emprestimos_atrasados(cursor):
    cursor.execute("""
    SELECT clientes.nome, emprestimos.valor, emprestimos.status
    FROM clientes
    JOIN emprestimos ON clientes.id_cliente = emprestimos.id_cliente
    WHERE emprestimos.status = 'atrasado'
    """)
    for row in cursor.fetchall():
        print(row)

def main():
    conn = sqlite3.connect('banco_projeto.db.db')
    cursor = conn.cursor()

    while True:
        print("\nEscolha o relatório:")
        print("1 - Resumo por cliente")
        print("2 - Ranking de saldo")
        print("3 - Empréstimos atrasados")
        print("0 - Sair")

        opcao = input("Digite a opção: ")

        if opcao == "1":
            resumo_por_cliente(cursor)
        elif opcao == "2":
            ranking_saldo(cursor)
        elif opcao == "3":
            emprestimos_atrasados(cursor)
        elif opcao == "0":
            break
        else:
            print("Opção inválida, tente novamente.")

    conn.close()

if __name__ == "__main__":
    main()
