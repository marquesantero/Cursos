-- Fonte SQL para Lakeflow Spark Declarative Pipelines. Consulte o módulo 11.
-- Ajuste o catálogo e o esquema da tabela de origem se necessário.
CREATE OR REFRESH MATERIALIZED VIEW dq_observada (
  CONSTRAINT sem_erro_local EXPECT (size(erros)=0),
  CONSTRAINT destino_conhecido EXPECT
    (destino IS NOT NULL AND destino IN ('ISOLAR','CANDIDATO')) ON VIOLATION FAIL UPDATE
) AS SELECT lote,evento,versao,erros,avisos,destino
FROM workspace.curso_qualidade_sql.dq_avaliada WHERE corte='PRAZO';

CREATE OR REFRESH MATERIALIZED VIEW dq_candidatas (
  CONSTRAINT elegivel EXPECT (destino='CANDIDATO') ON VIOLATION DROP ROW
) AS SELECT * FROM dq_observada;

CREATE OR REFRESH MATERIALIZED VIEW dq_isoladas AS
SELECT * FROM dq_observada WHERE destino='ISOLAR';
