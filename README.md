# Projeto Pratico - API com Python e MySQL (Partes I a V)

Projeto consolidado e corrigido a partir dos materiais da disciplina **Back End - Frameworks** (CC - UNINASSAU).

## Estrutura do Projeto

- `database.sql`: criacao da base de dados `db_importDados`, tabelas `TB_TITULOS` e `LOG_TITULO`, view `VW_Resumo_Titulos` e trigger `TR_Baixar_Titulo`.
- `conexao.py`: configuracao centralizada de ligacao ao MySQL (aceita variaveis de ambiente `DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`).
- `titulos.xlsx`: planilha de exemplo pronta para importacao.
- `importarTitulos.py` *(Parte I)*: importa registos de `titulos.xlsx` para `TB_TITULOS`.
- `ListarTitulos.py` *(Parte I)*: lista titulos filtrados por situacao.
- `BaixarTitulo.py` *(Parte II)*: atualiza a situacao de um titulo e mostra o registo gerado pela trigger em `LOG_TITULO`.
- `InserirTitulo.py` *(Parte III)*: insere um novo titulo manualmente via terminal.
- `removerTitulo.py` *(Parte IV)*: remove um titulo apenas se a situacao for `QUITADO`.
- `acompanhamento.py` *(Parte V)*: interface web em Flask + endpoint JSON (`/api/titulos`) para visualizacao e acompanhamento dos titulos.

## Como Executar

1. **Criar o banco de dados no MySQL Workbench:**
   Execute o conteudo de `database.sql`.

2. **Ajustar a palavra-passe do MySQL (se necessario):**
   Edite `conexao.py` (por omissao `user='root'`, `password='DB_PASSWORD'`, `database='db_importDados'`).

3. **Instalar as dependencias Python:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Executar os scripts:**
   ```bash
   python importarTitulos.py
   python ListarTitulos.py
   python BaixarTitulo.py
   python InserirTitulo.py
   python removerTitulo.py
   python acompanhamento.py
   ```
   Ao executar `acompanhamento.py`, abra `http://127.0.0.1:5000` no navegador.
