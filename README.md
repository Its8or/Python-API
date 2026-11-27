# Sistema de Gestão de Títulos

> [!important]
> ESTE `README.MD` FOI GERADO POR IA.

Projeto prático desenvolvido em Python e MySQL para cadastrar, consultar, atualizar e acompanhar títulos financeiros. A aplicação inclui scripts interativos no terminal e uma interface web com Flask.

O projeto contém recursos para:

- importar títulos de uma planilha Excel;
- listar e filtrar títulos por situação;
- inserir títulos manualmente;
- atualizar a situação de um título;
- remover somente títulos quitados;
- consultar um resumo agregado por situação;
- acompanhar os dados em uma página web ou pela API JSON.

## Tecnologias

- Python 3
- MySQL
- mysql-connector-python
- Pandas e OpenPyXL
- Flask
- python-dotenv

## Estrutura do projeto

| Arquivo | Descrição |
|---|---|
| `database.sql` | Cria o banco, as tabelas, a view de resumo e o trigger de auditoria |
| `conexao.py` | Centraliza a conexão com o MySQL |
| `.env.example` | Modelo das variáveis de ambiente |
| `titulos.xlsx` | Planilha de exemplo para importação |
| `importarTitulos.py` | Importa os registros da planilha para o banco |
| `ListarTitulos.py` | Lista títulos e permite filtrar por situação |
| `InserirTitulo.py` | Cadastra um título por meio do terminal |
| `BaixarTitulo.py` | Atualiza a situação de um título |
| `removerTitulo.py` | Remove um título somente quando está `QUITADO` |
| `acompanhamento.py` | Executa o painel web e disponibiliza a API JSON |

## Banco de dados

O script `database.sql` cria o banco `db_importDados` e os seguintes componentes:

- `TB_TITULOS`: tabela principal dos títulos;
- `LOG_TITULO`: registra alterações de situação e valor;
- `VW_Resumo_Titulos`: reúne quantidade e valor total por situação;
- `TR_Baixar_Titulo`: gera registros de auditoria após alterações em títulos.

Execute o arquivo no MySQL Workbench, no MySQL Shell ou em outro cliente compatível:

```sql
SOURCE database.sql;
```

No Windows, caso seja necessário indicar o caminho completo, use:

```sql
SOURCE C:/Users/seu_usuario/caminho/para/Python-API/database.sql;
```

## Instalação

1. Certifique-se de que o Python 3 e o MySQL estão instalados.

2. Crie e ative um ambiente virtual:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Linux ou macOS:

```bash
source .venv/bin/activate
```

3. Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

4. Configure o arquivo `.env`:

```bash
copy .env.example .env
```

Em Linux ou macOS:

```bash
cp .env.example .env
```

Edite o `.env` e informe as credenciais do MySQL:

```dotenv
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=sua_senha
DB_NAME=db_importDados
```

`DB_PASSWORD` é obrigatória. `DB_HOST`, `DB_PORT`, `DB_USER` e `DB_NAME` possuem valores padrão no código.

## Uso

### Importar títulos da planilha

Coloque os dados em `titulos.xlsx` e execute:

```bash
python importarTitulos.py
```

A planilha deve conter estas colunas:

```text
IDTitulo
Descricao
DataTitulo
DataVencimento
IDCliente
NaturezaTitulo
ValorTitulo
SituacaoTitulo
```

As datas devem estar no formato aceito pelo Excel, como `AAAA-MM-DD`. Os IDs informados na planilha são importados pela aplicação; em caso de conflito de chave primária, o MySQL rejeitará o registro duplicado.

### Listar títulos

```bash
python ListarTitulos.py
```

Informe uma situação para filtrar, como `PENDENTE` ou `QUITADO`, ou pressione Enter para listar todos os títulos.

### Inserir um título

```bash
python InserirTitulo.py
```

Informe no terminal a descrição, as datas, o ID do cliente, a natureza, o valor e a situação.

### Atualizar a situação

```bash
python BaixarTitulo.py
```

Informe o ID e a nova situação. Exemplos: `PENDENTE`, `QUITADO` ou `CANCELADO`.

Quando a situação ou o valor é alterado, o trigger `TR_Baixar_Titulo` cria automaticamente um registro em `LOG_TITULO`.

### Remover um título

```bash
python removerTitulo.py
```

Somente títulos com situação `QUITADO` podem ser removidos. Títulos pendentes ou cancelados não são excluídos.

### Executar o painel web

```bash
python acompanhamento.py
```

Acesse:

```text
http://127.0.0.1:5000
```

## API JSON

### Listar todos os títulos

```http
GET /api/titulos
```

Exemplo:

```text
http://127.0.0.1:5000/api/titulos
```

### Filtrar por situação

```http
GET /api/titulos?situacao=PENDENTE
```

A resposta contém os títulos encontrados e o resumo agregado:

```json
{
  "titulos": [],
  "resumo": []
}
```
