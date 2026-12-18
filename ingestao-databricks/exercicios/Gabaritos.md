# Gabaritos comentados

### Solução 01 — Ambiente e permissões

Faça `SELECT current_catalog(), current_schema(), current_version()` no ambiente escolhido. Em Free Edition, comece com `workspace.curso_ingestao_ui` e `workspace.curso_ingestao_dev`, se o catálogo autorizado for workspace. A tarefa `05_contexto_job` exige Python em compute de notebook; Bronze, Silver, Gold e auditoria têm linguagem padrão SQL. No ambiente que você usar, confirme suporte a marcadores em DDL e ao Volume.

### Solução 02 — Escolha da abordagem

Para 50 CSVs recebidos mensalmente e validados por manifesto, COPY INTO ou READ_FILES com selo de lote são escolhas razoáveis. Para grande volume contínuo, Auto Loader com streaming table permite incremental e checkpoint. Compare limites de atraso, descoberta de arquivos e retenção dos objetos. Em ambos os casos faça deduplicação por identidade de negócio quando o produtor puder reenviar eventos.

### Solução 03 — Privilégios mínimos

Uploader: USE CATALOG, USE SCHEMA e WRITE VOLUME na origem. Job: ler volume, acessar containers, escrever nas tabelas de laboratório e executar os notebooks. Uma identidade de provisionamento pode criar schema/volume e conceder os acessos necessários. Analista: acesso ao schema de consumo e SELECT nas views Gold que lhe competem. Teste grants herdados antes de compartilhar a visão.

### Solução 04 — JSON e linhas físicas

Os arquivos NDJSON da entrada têm um documento por linha, salvo o erro introduzido no exercício. A amostra `formatos/json_multilinha/catalogo.json` representa um array com dois objetos em várias linhas físicas. Em `06_ler_formatos`, `multiLine => true` permite obter os dois objetos. Não use a contagem de linhas físicas de um JSON multilinha como número de documentos.

### Solução 05 — Imutabilidade da entrega

Compare a observação com o manifesto original. Um hash ou checksum criptográfico do conteúdo por arquivo mostra alteração de bytes. O selo da Bronze registra hash agregado, contagem e origem. Corrija o produtor e publique outro lote com nova versão se o conteúdo muda de propósito. Evite usar apenas o timestamp de modificação para recuperar a identidade.

### Solução 06 — COPY INTO e a chave SKU

Em um destino novo, o primeiro `COPY INTO` carrega quatro linhas e o segundo carrega zero. O total é quatro e existem três SKUs distintos. A1 tem duas observações porque está em dois arquivos. Para um estado de estoque, use uma ordem de negócio informada na carga, não uma ordem baseada em posição física do arquivo.

```sql
SELECT COUNT(*) AS linhas, COUNT(DISTINCT sku) AS skus FROM lab_copy_estoque;
```

### Solução 07 — Schema drift e threshold de rejeição

Preserve `cupom` no JSON bruto. Antes de incluí-lo na Silver, atualize o contrato e teste os consumidores. Para um `valor` que não pode ser convertido, registre `VALOR_INVALIDO` e encaminhe a linha para a quarentena.

- **2 de 10 rejeitadas.** A taxa de 20% atinge o threshold de revisão do item 17.01. Avise a equipe. Se as demais validações passarem, publique as linhas aceitas.
- **10 de 10 rejeitadas.** Bloqueie a publicação. O fluxo do laboratório já trata a rejeição total como falha.
- **0 linhas lidas.** A taxa é indefinida. Suspenda a publicação até conferir o manifesto e confirmar se uma entrega vazia era esperada.

### Solução 08 — Classificar o tipo de conflito

l002 contém as imagens 56,00 e 99,00 para a chave 1005/2. Como nenhuma versão 2 de 1005 existe no ledger, ambas ficam em `CONFLITO_NO_LOTE`. l003 traz 999,00 para 1001/1, mas a versão 1 já havia sido aceita com 100,00. A divergência vai para `CONFLITO_HISTORICO`. Uma reentrega da imagem original continua `REPLAY`.

```sql
SELECT lote_id, motivo, id_pedido, sequencia FROM quarentena_pedidos
WHERE motivo LIKE 'CONFLITO%' ORDER BY lote_id, id_pedido, sequencia, arquivo;
```

### Solução 09 — Tombstones

1003 fica excluído na sequência 2 e 1008 fica excluído na sequência 1. O replay da sequência 1 de 1003 não rebaixa a versão do destino. O evento D de 1008 sem versão I prévia estabelece um tombstone. O filtro `WHERE NOT excluido` exclui ambas as chaves da Gold.

### Solução 10 — Recorte de backfill

Use a janela `[2026-01-02, 2026-01-04)`. Leia toda a Silver ativa correspondente e substitua por uma única escrita. Compare o estado recomposto e o estado de referência com `EXCEPT ALL` nos dois sentidos. Execute somente na cópia do laboratório. Uma entrada incorretamente vazia também pode excluir o recorte, portanto a completude deve ser confirmada antes.

### Solução 11 — Escopos dos parâmetros

O target resolve `esquema` no bundle, o job ou o operador escolhe `lote_id` no run, `contexto` produz `origem_path` como task value e `{{job.run_id}}` origina `execucao` na auditoria. O notebook Bronze recebe o caminho como `:origem_path` e o vincula à chamada de READ_FILES. SQL lê os valores, enquanto a resolução das chaves de transporte ocorre fora da consulta.

### Solução 12 — DAG no workspace

Configure as tarefas com os nomes `contexto`, `bronze`, `silver`, `gold`, `auditoria` e referências conforme o roteiro UI. O caminho publicado em `contexto` para l001 termina em `/entrada/pedidos/l001/`. O caso de l001 tem 8 linhas Bronze, 3 rejeitadas e 5 versões atribuídas ao lote. `auditoria` tem `ALL_DONE` para registrar estados de falha após as etapas.

### Solução 13 — Notebook master ou Run Job?

Use Jobs para uma cadeia de produção com janela, dependências, observabilidade e recuperação. Use `dbutils.notebook.run` como ferramenta de invocação imperativa quando o fluxo realmente precisa abrir notebooks dinamicamente. O filho consulta as decisões já persistidas em Delta e devolve um JSON pequeno com as contagens. Use Run Job para composição entre dois jobs com grafos e parâmetros versionados.

### Solução 14 — Task value literal

Confirme se o produtor `contexto` publica a chave `origem_path` em um run real, se `contexto` é a dependência da Bronze, se o nome da tarefa e chave estão corretos e se a string foi colocada em Notebook task > Parameters. Não insira `{{...}}` no SQL de um notebook. Use `:origem_path`. Confira também se não há um job parameter com a mesma chave sobrescrevendo o parâmetro da tarefa.

### Solução 15 — Streaming incremental

Com só `01_baseline.json`, a Bronze declarativa lê cinco eventos. A repetição com o mesmo checkpoint não inclui dados novos. A chegada de `02_mudancas.json` acrescenta quatro linhas, uma delas é D. A tabela de estado troca 1001 para 120,00 e remove o estado ativo de 1003. A Gold declarativa passa a 280,00 após a segunda parte. Em `04_expectations.json`, a expectation `contrato_pedido` descarta da saída tipada o evento com valor negativo. Ele permanece na Bronze.

### Solução 16 — Snapshots e exclusões implícitas

Compare snapshots de mesma cobertura e confirme completude antes de interpretar uma ausência como delete. Armazene a versão, a hora da origem e os critérios de recorte. Um snapshot filtrado para uma região não pode remover chaves das outras regiões. AUTO CDC FROM SNAPSHOT compara snapshots completos em sequência. Na interface SQL do pipeline, use `WITH VERSION` para selecionar a próxima versão a cada atualização. Preserve as fontes para refazer a comparação.

### Solução 17 — ERP e API

Para ERP com deletes, prefira CDC gerenciado quando houver fonte e conectividade compatíveis. Combine snapshot inicial e posição no log. Verifique chaves primárias, retenção e comportamento para DDL. Para API, use autenticação gerenciada, pagine por cursor, imponha rate limit, grave cada página e seu checkpoint, e publique um manifesto ao final. Repetir uma requisição pode duplicar entrega; faça upsert ou dedup com a chave e a versão corretas.

### Solução 18 — Incidente de imutabilidade

Execute o cenário só no namespace descartável. O selo da primeira execução representa o conteúdo antigo. Adicionar `adicao_proibida.jsonl` na mesma pasta muda assinatura e deve falhar na Bronze. O job bloqueia Silver/Gold e pode registrar o estado da tentativa na auditoria. A solução é retornar a origem imutável ou registrar outra entrega, nunca editar o selo para silenciar o erro.

### Solução 19 — Retenção e SLA

Se consumidores podem ficar sete dias parados, garanta margem além de sete dias para ler o log/CDF e retomar em carga. No pipeline Lakeflow, `pipelines.cdc.tombstoneGCThresholdInSeconds` vale 604800 segundos. Esse threshold mantém o tombstone, o registro de exclusão, por sete dias antes que possa ser removido. Para um atraso previsto de cinco dias, sobram dois dias de margem. Verifique se a margem cobre também o tempo necessário para reparar uma falha. A retenção de 30 dias precisa cobrir requisitos do dono dos dados e as fontes necessárias para backfills. Checkpoints ajudam na retomada, mas não preservam uma origem removida.

### Solução 20 — Testar, promover, recuperar

Use verificação local dos dados, validação de bundle e smoke test no ambiente real. Exercite execução completa, repetição, atraso, conflito e falha seguida de retomada. Promova um commit identificado após aceite. Se fizer rollback de código, avalie alterações de schema já persistidas. Para reparar dados, compare a versão anterior ou recalcule a faixa afetada. Time travel e RESTORE dependem de retenção.

### Solução 21 — Aceite do projeto

Após l003, a Silver tem 8 registros no estado, dos quais 6 ativos, 12 versões no ledger, 23 linhas Bronze e 7 rejeições. O total da Gold é 230,00. Reaplicar l002 não diminui as sequências aplicadas e não ressuscita nenhum tombstone. O último estado de 1002 continua ESTORNADO. No notebook 50, use `fase=l003` após esse replay.

```sql
SELECT COUNT(*) AS fisicos, COUNT_IF(NOT excluido) AS ativos,
       SUM(valor) FILTER (WHERE NOT excluido AND status = 'PAGO') AS receita
FROM silver_pedidos;
```
