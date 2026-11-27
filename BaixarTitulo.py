import mysql.connector
from conexao import obter_conexao


def baixar_titulo():
    conn = None
    cursor = None
    try:
        conn = obter_conexao()
        cursor = conn.cursor()

        id_titulo = int(input("Informe o ID do titulo: "))
        nova_situacao = input("Informe a nova situacao (ex: QUITADO, PENDENTE, CANCELADO): ").strip().upper()

        sql_update = """
            UPDATE TB_TITULOS
            SET SituacaoTitulo = %s
            WHERE IDTitulo = %s
        """
        cursor.execute(sql_update, (nova_situacao, id_titulo))
        conn.commit()

        if cursor.rowcount == 0:
            print(f"\nNenhum titulo encontrado com ID {id_titulo} ou situacao ja estava igual.")
        else:
            print(f"\nTitulo ID {id_titulo} atualizado para '{nova_situacao}'.")

        sql_log = "SELECT * FROM LOG_TITULO WHERE idtitulo = %s"
        cursor.execute(sql_log, (id_titulo,))
        print("\nRegistos na tabela LOG_TITULO:")
        for row in cursor.fetchall():
            print(row)

    except mysql.connector.Error as err:
        print(f"\nErro no Banco de Dados: {err}")
    except ValueError:
        print("\nErro: Certifique-se de digitar um numero valido para o ID.")
    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()
            print("\nConexao encerrada com sucesso.")


if __name__ == "__main__":
    baixar_titulo()
