-- Fonte declarativa. Adicione este arquivo à definição de um Lakeflow pipeline.
-- Configuração do pipeline: curso.pedidos_path = /Volumes/<catalogo>/<esquema>/landing/pipeline/pedidos/
-- Simulação com imagem completa e uma imagem por chave e sequência.

CREATE OR REFRESH STREAMING TABLE pl_bronze_pedidos
AS SELECT id_evento, id_pedido, sequencia, operacao, criado_em, status, canal, valor,
          _rescued_data, _metadata.file_path AS arquivo
FROM STREAM READ_FILES(
  '${curso.pedidos_path}', format => 'json',
  schema => 'id_evento STRING, id_pedido BIGINT, sequencia BIGINT, operacao STRING, criado_em STRING, status STRING, canal STRING, valor STRING, cupom STRING',
  schemaEvolutionMode => 'rescue', rescuedDataColumn => '_rescued_data'
);

CREATE OR REFRESH STREAMING TABLE pl_eventos_pedidos (
  CONSTRAINT chave_presente EXPECT (
    id_evento IS NOT NULL AND id_evento <> ''
    AND id_pedido IS NOT NULL AND id_pedido > 0 AND sequencia IS NOT NULL AND sequencia > 0
  ) ON VIOLATION DROP ROW,
  CONSTRAINT contrato_pedido EXPECT (
    operacao IS NOT NULL AND operacao IN ('I', 'U', 'D')
    AND valor IS NOT NULL AND valor >= 0 AND criado_em IS NOT NULL
    AND canal IS NOT NULL AND canal IN ('APP', 'WEB')
    AND status IS NOT NULL AND status IN ('PAGO', 'PENDENTE', 'CANCELADO', 'ESTORNADO')
    AND _rescued_data IS NULL
  ) ON VIOLATION DROP ROW
) AS SELECT TRIM(id_evento) AS id_evento, id_pedido, sequencia, UPPER(operacao) AS operacao,
            TRY_CAST(criado_em AS TIMESTAMP) AS criado_em, UPPER(status) AS status, UPPER(canal) AS canal,
            CASE WHEN valor RLIKE '^-?[0-9]+([.][0-9]{1,2})?$'
                 THEN TRY_CAST(valor AS DECIMAL(18,2)) END AS valor, _rescued_data
FROM STREAM(pl_bronze_pedidos);

CREATE OR REFRESH STREAMING TABLE pl_pedidos_scd1
TBLPROPERTIES ('pipelines.cdc.tombstoneGCThresholdInSeconds' = '604800');

CREATE FLOW pl_aplicar_pedidos AS AUTO CDC INTO pl_pedidos_scd1
FROM STREAM(pl_eventos_pedidos)
KEYS (id_pedido)
APPLY AS DELETE WHEN operacao = 'D'
SEQUENCE BY sequencia
COLUMNS * EXCEPT (operacao, _rescued_data)
STORED AS SCD TYPE 1;

CREATE OR REFRESH STREAMING TABLE pl_pedidos_scd2
TBLPROPERTIES ('pipelines.cdc.tombstoneGCThresholdInSeconds' = '604800');

CREATE FLOW pl_historico_pedidos AS AUTO CDC INTO pl_pedidos_scd2
FROM STREAM(pl_eventos_pedidos)
KEYS (id_pedido)
APPLY AS DELETE WHEN operacao = 'D'
SEQUENCE BY sequencia
COLUMNS * EXCEPT (operacao, _rescued_data)
STORED AS SCD TYPE 2;

CREATE OR REFRESH MATERIALIZED VIEW pl_receita
AS SELECT CAST(criado_em AS DATE) AS dia_pedido, canal,
          COUNT(*) AS pedidos_ativos, COUNT_IF(status = 'PAGO') AS pedidos_pagos,
          COALESCE(SUM(valor) FILTER (WHERE status = 'PAGO'), 0) AS receita_paga
FROM pl_pedidos_scd1 GROUP BY CAST(criado_em AS DATE), canal;
