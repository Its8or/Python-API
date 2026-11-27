import mysql.connector
from conexao import obter_conexao


def inserir_titulo():
    conn = None
    cursor = None
    try:
        conn = obter_conexao()
        cursor = conn.cursor()

        descricao = input("Informe a descricao do titulo......: ").strip()
        data_titulo = input("Digite a data do titulo (AAAA-MM-DD): ").strip()
        data_venc = input("Data de vencimento (AAAA-MM-DD)....: ").strip()
        id_cliente = int(input("Codigo do cliente (ID).............: "))
        natureza = input("Natureza do titulo.................: ").strip()
        valor = float(input("Digite o valor do titulo...........: "))
        situacao = input("Situacao do titulo.................: ").strip().upper()

        sql = """
            INSERT INTO TB_TITULOS
            (Descricao, DataTitulo, DataVencimento, IDCliente, NaturezaTitulo, ValorTitulo, SituacaoTitulo)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        valores = (descricao, data_titulo, data_venc, id_cliente, natureza, valor, situacao)

        cursor.execute(sql, valores)
        conn.commit()
        print("\nTitulo inserido com sucesso!")

    except mysql.connector.Error as err:
        print(f"\nErro no Banco de Dados: {err}")
    except ValueError:
        print("\nErro: Certifique-se de digitar numeros validos para ID e Valor.")
    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()


if __name__ == "__main__":
    inserir_titulo()
