-- Farol · Laboratório 11.03 de Lakeflow Spark Declarative Pipelines
-- Prepare dq_avaliada em 4.02 e confira o recorte PRAZO em 11.02.
-- Use este arquivo como fonte do pipeline. Ajuste o catálogo e o schema da origem.
-- Escolha outro schema para o destino. Execute uma atualização sob demanda.

-- 1. Acompanhe B/204. O evento deve aparecer aqui com dois motivos de erro.
-- A primeira expectativa mede a violação. Um destino desconhecido interrompe o fluxo.
CREATE OR REFRESH MATERIALIZED VIEW dq_observada (
  CONSTRAINT sem_erro_local EXPECT (size(erros)=0),
  CONSTRAINT destino_conhecido EXPECT
    (destino IS NOT NULL AND destino IN ('ISOLAR','CANDIDATO')) ON VIOLATION FAIL UPDATE
) AS SELECT lote,evento,versao,erros,avisos,destino
FROM workspace.curso_qualidade_sql.dq_avaliada WHERE corte='PRAZO';

-- 2. Só os candidatos seguem para conciliação. Ainda falta conferir o extrato.
-- DROP ROW vale para esta saída. A observação de origem continua disponível.
CREATE OR REFRESH MATERIALIZED VIEW dq_candidatas (
  CONSTRAINT elegivel EXPECT (destino='CANDIDATO') ON VIOLATION DROP ROW
) AS SELECT * FROM dq_observada;

-- 3. Leia a origem preservada para recuperar inclusive B/204.
-- Confira 14 observados, 8 candidatos e 6 isolados na primeira atualização completa.
-- Use a comparação por chave de 11.04 antes de interpretar os contadores de 11.05.
CREATE OR REFRESH MATERIALIZED VIEW dq_isoladas AS
SELECT * FROM dq_observada WHERE destino='ISOLAR';
