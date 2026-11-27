-- Script SQL consolidado - Trilha Pratica Python e MySQL
CREATE DATABASE IF NOT EXISTS db_importDados
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_unicode_ci;

USE db_importDados;

-- Tabela principal de titulos (Parte I)
CREATE TABLE IF NOT EXISTS TB_TITULOS (
    IDTitulo INT PRIMARY KEY AUTO_INCREMENT,
    Descricao VARCHAR(120) NOT NULL,
    DataTitulo DATE NOT NULL,
    DataVencimento DATE NOT NULL,
    IDCliente INT NOT NULL,
    NaturezaTitulo VARCHAR(50) NOT NULL,
    ValorTitulo DECIMAL(10, 2) NOT NULL,
    SituacaoTitulo VARCHAR(20) NOT NULL
);

-- Tabela de log de auditoria (Parte II)
CREATE TABLE IF NOT EXISTS LOG_TITULO (
    idlog INT PRIMARY KEY AUTO_INCREMENT,
    idtitulo INT NOT NULL,
    datalog DATE NOT NULL,
    valor_old DECIMAL(10, 2),
    valor_new DECIMAL(10, 2),
    situacao VARCHAR(25) NOT NULL
);

-- View de resumo de titulos (Parte II)
CREATE OR REPLACE VIEW VW_Resumo_Titulos AS
SELECT
    SituacaoTitulo,
    COUNT(*) AS Qtde_Titulos,
    SUM(ValorTitulo) AS Total_Valor,
    SUM(CASE WHEN UPPER(SituacaoTitulo) = 'PENDENTE' THEN 1 ELSE 0 END) AS Pendente,
    SUM(CASE WHEN UPPER(SituacaoTitulo) = 'QUITADO' THEN 1 ELSE 0 END) AS Quitado
FROM TB_TITULOS
GROUP BY SituacaoTitulo;

-- Trigger para registar alteracoes em LOG_TITULO (Parte II)
DROP TRIGGER IF EXISTS TR_Baixar_Titulo;

DELIMITER //
CREATE TRIGGER TR_Baixar_Titulo
AFTER UPDATE ON TB_TITULOS
FOR EACH ROW
BEGIN
    IF OLD.SituacaoTitulo <> NEW.SituacaoTitulo OR OLD.ValorTitulo <> NEW.ValorTitulo THEN
        INSERT INTO LOG_TITULO (
            idtitulo,
            datalog,
            valor_old,
            valor_new,
            situacao
        )
        VALUES (
            NEW.IDTitulo,
            CURDATE(),
            OLD.ValorTitulo,
            NEW.ValorTitulo,
            NEW.SituacaoTitulo
        );
    END IF;
END //
DELIMITER ;
