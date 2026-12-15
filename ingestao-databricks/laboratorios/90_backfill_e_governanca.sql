-- Databricks notebook source
-- Execute cada bloco separadamente no schema de laboratório, depois da Gold.
-- Esta cópia separa o experimento da Gold operacional.
USE CATALOG workspace;
USE SCHEMA curso_ingestao_ui;
CREATE OR REPLACE TABLE lab_gold_backfill USING DELTA AS SELECT * FROM gold_receita_diaria;

-- COMMAND ----------
-- Recrie o intervalo [02/01, 04/01) com a cobertura completa dos dias.
INSERT INTO lab_gold_backfill
REPLACE WHERE dia_pedido >= DATE '2026-01-02' AND dia_pedido < DATE '2026-01-04'
SELECT dia_pedido, canal, COUNT(*) AS pedidos_ativos,
       COUNT_IF(status = 'PAGO') AS pedidos_pagos,
       CAST(COALESCE(SUM(valor) FILTER (WHERE status = 'PAGO'), 0) AS DECIMAL(28,2)) AS receita_paga
FROM silver_pedidos
WHERE NOT excluido AND dia_pedido >= DATE '2026-01-02' AND dia_pedido < DATE '2026-01-04'
GROUP BY dia_pedido, canal;

-- COMMAND ----------
-- Um resultado vazio na origem precisa ser intencional. REPLACE WHERE pode apagar o recorte.
WITH sobras AS (SELECT * FROM lab_gold_backfill EXCEPT ALL SELECT * FROM gold_receita_diaria),
     faltas AS (SELECT * FROM gold_receita_diaria EXCEPT ALL SELECT * FROM lab_gold_backfill)
SELECT 'a_mais' AS diferenca, COUNT(*) AS linhas FROM sobras
UNION ALL SELECT 'a_menos', COUNT(*) FROM faltas;

-- COMMAND ----------
-- Contrato de consumo com agregação e nomes estáveis.
CREATE OR REPLACE VIEW v_receita_consumo AS
SELECT dia_pedido, canal, pedidos_pagos, receita_paga FROM gold_receita_diaria;

-- COMMAND ----------
-- Inspecione somente no laboratório. A saída pode incluir identidade e IDs.
DESCRIBE HISTORY lab_gold_backfill LIMIT 5;

-- COMMAND ----------
-- Exemplo de privilégios. Descomente após adaptar o grupo e validar grants herdados.
-- GRANT USE CATALOG ON CATALOG workspace TO `analistas_ingestao`;
-- GRANT USE SCHEMA ON SCHEMA workspace.curso_ingestao_ui TO `analistas_ingestao`;
-- GRANT SELECT ON VIEW workspace.curso_ingestao_ui.v_receita_consumo TO `analistas_ingestao`;
