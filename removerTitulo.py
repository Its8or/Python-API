import mysql.connector
from conexao import obter_conexao


def remover_titulo_quitado():
    conn = None
    cursor = None
    try:
        conn = obter_conexao()
        cursor = conn.cursor()

        id_titulo = int(input("Informe o ID do titulo que deseja remover: "))
        situacao_exigida = "QUITADO"

        sql = """
            DELETE FROM TB_TITULOS
            WHERE IDTitulo = %s AND UPPER(SituacaoTitulo) = %s
        """
        cursor.execute(sql, (id_titulo, situacao_exigida))
        conn.commit()

        if cursor.rowcount > 0:
            print(f"\nTitulo ID {id_titulo} removido com sucesso!")
        else:
            print(f"\nNenhum titulo foi removido. Verifique se o ID {id_titulo} existe e se a situacao esta como 'QUITADO'.")

    except mysql.connector.Error as err:
        print(f"\nErro no Banco de Dados: {err}")
    except ValueError:
        print("\nErro: Certifique-se de digitar um numero valido para o ID.")
    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()


if __name__ == "__main__":
    remover_titulo_quitado()
