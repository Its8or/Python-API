import os
import pandas as pd
import mysql.connector
from conexao import obter_conexao


def importar_titulos(caminho_excel="titulos.xlsx"):
    if not os.path.exists(caminho_excel):
        print(f"Erro: Ficheiro '{caminho_excel}' nao encontrado.")
        return

    conn = None
    cursor = None
    try:
        df = pd.read_excel(caminho_excel)
        df.columns = df.columns.str.strip().str.lower()

        conn = obter_conexao()
        cursor = conn.cursor()

        sql = """
            INSERT INTO TB_TITULOS
            (IDTitulo, Descricao, DataTitulo, DataVencimento, IDCliente, NaturezaTitulo, ValorTitulo, SituacaoTitulo)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """

        inseridos = 0
        for _, row in df.iterrows():
            data_titulo = pd.to_datetime(row["datatitulo"]).strftime("%Y-%m-%d")
            data_venc = pd.to_datetime(row["datavencimento"]).strftime("%Y-%m-%d")

            values = (
                int(row["idtitulo"]) if pd.notna(row.get("idtitulo")) else None,
                str(row["descricao"]),
                data_titulo,
                data_venc,
                int(row["idcliente"]),
                str(row["naturezatitulo"]),
                float(row["valortitulo"]),
                str(row["situacaotitulo"]).upper(),
            )
            cursor.execute(sql, values)
            inseridos += 1

        conn.commit()
        print(f"Importacao concluida com sucesso! {inseridos} titulo(s) inserido(s).")

    except mysql.connector.Error as err:
        print(f"Erro no Banco de Dados: {err}")
    except KeyError as err:
        print(f"Erro: Coluna esperada nao encontrada no Excel: {err}")
    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()


if __name__ == "__main__":
    importar_titulos()
