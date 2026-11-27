import mysql.connector
from conexao import obter_conexao


def listar_titulos():
    conn = None
    cursor = None
    try:
        conn = obter_conexao()
        cursor = conn.cursor()

        situacao = input("Digite a Situacao do Titulo para filtrar (deixe vazio para todos): ").strip()

        if situacao:
            sql = "SELECT * FROM TB_TITULOS WHERE UPPER(SituacaoTitulo) = UPPER(%s)"
            cursor.execute(sql, (situacao,))
            print(f"\nTitulos com situacao: {situacao}")
        else:
            sql = "SELECT * FROM TB_TITULOS"
            cursor.execute(sql)
            print("\nTodos os titulos:")

        resultados = cursor.fetchall()
        if not resultados:
            print("Nenhum titulo encontrado.")
        else:
            for row in resultados:
                print(row)

    except mysql.connector.Error as err:
        print(f"Erro no Banco de Dados: {err}")
    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()


if __name__ == "__main__":
    listar_titulos()
