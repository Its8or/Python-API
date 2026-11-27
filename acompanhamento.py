from flask import Flask, jsonify, render_template_string, request
import mysql.connector
from conexao import obter_conexao

app = Flask(__name__)

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="pt">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Acompanhamento de Titulos</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 2rem; background: #f5f7fa; color: #1f2937; }
        h1 { margin-bottom: 0.25rem; }
        .sub { color: #6b7280; margin-bottom: 1.5rem; }
        .cards { display: flex; gap: 1rem; flex-wrap: wrap; margin-bottom: 1.5rem; }
        .card { background: #fff; padding: 1rem 1.25rem; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); min-width: 180px; }
        .card strong { display: block; font-size: 1.3rem; margin-top: 0.25rem; }
        .toolbar { margin-bottom: 1rem; display: flex; gap: 0.5rem; align-items: center; }
        select, button { padding: 0.5rem 0.75rem; border-radius: 6px; border: 1px solid #d1d5db; }
        button { background: #2563eb; color: #fff; border: none; cursor: pointer; }
        table { width: 100%; border-collapse: collapse; background: #fff; border-radius: 8px; overflow: hidden; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }
        th, td { padding: 0.75rem 1rem; text-align: left; border-bottom: 1px solid #e5e7eb; }
        th { background: #1e293b; color: #fff; }
        .badge { padding: 0.2rem 0.55rem; border-radius: 999px; font-size: 0.8rem; font-weight: bold; }
        .QUITADO { background: #dcfce7; color: #166534; }
        .PENDENTE { background: #fef3c7; color: #92400e; }
        .CANCELADO { background: #fee2e2; color: #991b1b; }
    </style>
</head>
<body>
    <h1>Acompanhamento de Titulos</h1>
    <p class="sub">Painel web ligado ao MySQL (db_importDados)</p>

    <div class="cards">
        {% for item in resumo %}
        <div class="card">
            <span>{{ item.SituacaoTitulo }} ({{ item.Qtde_Titulos }})</span>
            <strong>R$ {{ "%.2f"|format(item.Total_Valor or 0) }}</strong>
        </div>
        {% endfor %}
    </div>

    <form class="toolbar" method="get">
        <label for="situacao">Filtrar por situacao:</label>
        <select name="situacao" id="situacao">
            <option value="">Todas</option>
            <option value="PENDENTE" {% if situacao == 'PENDENTE' %}selected{% endif %}>PENDENTE</option>
            <option value="QUITADO" {% if situacao == 'QUITADO' %}selected{% endif %}>QUITADO</option>
            <option value="CANCELADO" {% if situacao == 'CANCELADO' %}selected{% endif %}>CANCELADO</option>
        </select>
        <button type="submit">Filtrar</button>
    </form>

    <table>
        <thead>
            <tr>
                <th>ID</th>
                <th>Descricao</th>
                <th>Data Titulo</th>
                <th>Vencimento</th>
                <th>ID Cliente</th>
                <th>Natureza</th>
                <th>Valor</th>
                <th>Situacao</th>
            </tr>
        </thead>
        <tbody>
            {% for t in titulos %}
            <tr>
                <td>{{ t.IDTitulo }}</td>
                <td>{{ t.Descricao }}</td>
                <td>{{ t.DataTitulo }}</td>
                <td>{{ t.DataVencimento }}</td>
                <td>{{ t.IDCliente }}</td>
                <td>{{ t.NaturezaTitulo }}</td>
                <td>R$ {{ "%.2f"|format(t.ValorTitulo) }}</td>
                <td><span class="badge {{ t.SituacaoTitulo|upper }}">{{ t.SituacaoTitulo }}</span></td>
            </tr>
            {% else %}
            <tr><td colspan="8">Nenhum titulo encontrado.</td></tr>
            {% endfor %}
        </tbody>
    </table>
</body>
</html>
"""


def consultar_dados(situacao=""):
    conn = obter_conexao()
    cursor = conn.cursor(dictionary=True)
    try:
        if situacao:
            cursor.execute(
                "SELECT * FROM TB_TITULOS WHERE UPPER(SituacaoTitulo) = UPPER(%s) ORDER BY IDTitulo",
                (situacao,),
            )
        else:
            cursor.execute("SELECT * FROM TB_TITULOS ORDER BY IDTitulo")
        titulos = cursor.fetchall()

        cursor.execute("SELECT * FROM VW_Resumo_Titulos")
        resumo = cursor.fetchall()
        return titulos, resumo
    finally:
        cursor.close()
        conn.close()


@app.route("/")
def index():
    situacao = request.args.get("situacao", "").strip()
    try:
        titulos, resumo = consultar_dados(situacao)
        return render_template_string(HTML_TEMPLATE, titulos=titulos, resumo=resumo, situacao=situacao)
    except mysql.connector.Error as err:
        return f"<h3>Erro ao ligar ao MySQL: {err}</h3>", 500


@app.route("/api/titulos", methods=["GET"])
def api_titulos():
    situacao = request.args.get("situacao", "").strip()
    try:
        titulos, resumo = consultar_dados(situacao)
        for t in titulos:
            t["DataTitulo"] = str(t["DataTitulo"])
            t["DataVencimento"] = str(t["DataVencimento"])
            t["ValorTitulo"] = float(t["ValorTitulo"])
        for r in resumo:
            r["Total_Valor"] = float(r["Total_Valor"] or 0)
        return jsonify({"titulos": titulos, "resumo": resumo})
    except mysql.connector.Error as err:
        return jsonify({"erro": str(err)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
