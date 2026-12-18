# Operação e recuperação do fluxo de pedidos

## Contratos de execução

Em produção, o produtor fecha o lote com um manifesto e publica caminhos imutáveis. Neste curso, o manifesto fornecido verifica os bytes das amostras; o selo do laboratório calcula uma assinatura sobre os pares arquivo e hash de linha observados pela Bronze. O `lote_id` é uma unidade de replay de arquivo. `execucao` é uma tentativa ou run. `id_pedido + sequencia` é a identidade de negócio de uma versão. No laboratório, o operador confere se o upload está completo antes do primeiro run, e o selo impede mudanças depois disso. Para produção, faça a primeira validação do selo contra um manifesto assinado/versionado e use um escritor por schema. A exclusão mútua deve incluir todos os jobs que escrevem no mesmo destino. A concorrência configurada no job não coordena escritores externos.

Perda de compute durante Bronze, Silver ou Gold pode deixar etapas anteriores confirmadas. Uma transação Delta de tabela única não cobre o DAG todo. As etapas retomam a partir de chaves persistentes. No projeto, repetir o lote reusa o selo e as decisões gravadas, e a Gold reconstrói seu snapshot após conferir que as decisões aceitas estão no ledger e que o estado corrente equivale à última versão registrada por pedido.

**Quando a rejeição bloqueia a Gold?** O item 17.01 do notebook simula um threshold de revisão de 20%. Com 2 de 10 linhas rejeitadas, a consulta sinaliza `REVISAR`. O job do laboratório não aplica esse alerta automaticamente. Ele bloqueia a Gold se o lote estiver ausente, se a Silver estiver incompleta ou se nenhuma linha tiver sido aceita. Também confere o ledger e o estado atual antes de publicar.

## Triagem de incidentes

| Sintoma | Evidência | Ação |
|---|---|---|
| Origem ausente | Path, volume, READ VOLUME e nome do lote | Confirmar o manifesto e a pasta. Publicar os arquivos faltantes antes da primeira tentativa. |
| Assinatura mudou | `controle_lotes` e digest da origem | Congelar a entrada e reconciliar com o produtor. Restaurar a versão publicada ou criar novo lote para a correção aprovada. |
| Bronze terminou e Silver falhou | Decisões, ledger, estado vigente e resultado das tarefas | Revisar em qual escrita parou. Repetir a Silver com o mesmo lote e executar a Gold depois da reconciliação do estado. |
| Rejeição de schema | JSON e motivo na quarentena de operador | Corrigir contrato ou dados em ambiente de teste. Planejar novo lote. Proteger acesso ao payload. |
| Conflito de versão | Chave, sequência e hash no ledger | Ir ao sistema de origem. Nunca substituir uma imagem vigente escolhendo um empate arbitrariamente. |
| Gold fora de sincronia | `50_aceite_e_operacao`, histórico, contagens | Recalcular o snapshot após estabilizar Silver. Reconciliar o recorte e também os totais fora dele. |
| Backlog crescente | Job runs, pipeline progress, arquivos pendentes | Investigar capacidade, chegada de arquivos pequenos, eventos não processados e crescimento de volume. |

## Replay, backfill e recuperação

- **Replay de entrega** usa o mesmo ID com o mesmo conteúdo. O laboratório espera zero novos efeitos de negócio após execução completa.
- **Correção de dados** usa nova entrega e versão monotônica. Para corrigir o significado de uma versão histórica, trate a política com o dono da origem. O laboratório rejeita alteração da mesma versão.
- **Backfill de Gold** produz um recorte completo para `REPLACE WHERE`. Guarde limites de data semiabertos e confira dias cobertos. Uma origem vazia pode deletar o recorte. O [notebook de backfill](../laboratorios/90_backfill_e_governanca.ipynb) opera uma cópia.
- **Time travel** consulta uma versão retida. Escolha operações por versão e timestamp. `DESCRIBE HISTORY ... LIMIT n` mostra as últimas operações, inclusive de outras execuções. `RESTORE` é uma escrita nova e consumidores de CDF podem receber mudanças correspondentes. Valide retenção do log e dos arquivos da tabela.
- **Auto Loader** usa estado para descobrir o que já foi processado. Um novo checkpoint define outra história de processamento. Um full refresh pode exigir que todos os arquivos necessários ainda existam. Execute primeiro em um ambiente isolado.

## Indicadores do exemplo

| Fase | Bronze acumulada | Rejeitadas acumuladas | Versões no ledger | Estado físico | Ativos | Receita paga |
|---|---:|---:|---:|---:|---:|---:|
| l001 | 8 | 3 | 5 | 5 | 5 | 195,00 |
| l002 | 16 | 6 | 9 | 6 | 5 | 280,00 |
| l003 | 23 | 7 | 12 | 8 | 6 | 230,00 |

A Bronze guarda 8 linhas de 9 lidas no primeiro lote. O ledger guarda versões aceitas. Na Silver, duas exclusões permanecem fisicamente no final e não entram na Gold. `auditoria_ingestao.versoes_atribuidas_ao_lote` registra o total histórico de versões que entraram pelo lote. Para medir novos inserts num replay, use as métricas da escrita daquela tentativa.

## Pacote de evidências para revisão

Guarde identificador do job/run, lote, versões Delta relevantes, resumo de qualidade, totais de aceite, motivo de eventual override e versão do código. Compartilhe métricas agregadas e evite exportar saídas que incluam payloads, e-mail, IDs de infraestrutura ou caminhos internos. Ao reportar duração, separe tempo de espera, execução de consulta e volume de dados.

## Limpeza depois dos exercícios

Pare o pipeline de laboratório, desabilite os triggers e confirme o schema de teste utilizado. Para recursos do bundle, use `bundle summary` e revise o plano antes de `bundle destroy`. Em SQL, remova views antes das tabelas que as alimentam. Você pode manter os dados para retomar os exercícios. A remoção de um volume gerenciado afeta seus arquivos. Trate essa remoção separadamente. Se rodou Auto Loader PySpark, pare a consulta antes de remover a tabela `py_stream_<experimento>` e as pastas do experimento. Se rodou a trilha declarativa, inspecione os objetos `pl_*` e remova os recursos correspondentes depois de registrar as evidências. [Gerenciar volumes](https://docs.databricks.com/aws/en/volumes/utility-commands).

```sql
-- Adapte o nome do schema de laboratório. Execute só depois de registrar as evidências.
DROP VIEW IF EXISTS workspace.curso_ingestao_ui.quarentena_pedidos;
DROP VIEW IF EXISTS workspace.curso_ingestao_ui.v_receita_consumo;
DROP TABLE IF EXISTS workspace.curso_ingestao_ui.lab_copy_estoque;
DROP TABLE IF EXISTS workspace.curso_ingestao_ui.lab_gold_backfill;
DROP TABLE IF EXISTS workspace.curso_ingestao_ui.lab_cdf_ingestao;
-- Revise individualmente bronze_pedidos, decisoes_pedidos, silver_eventos,
-- silver_pedidos, gold_receita_diaria, controle_lotes e auditoria_ingestao.
```

[Histórico Delta](https://docs.databricks.com/aws/en/tables/history) · [Sobrescrita seletiva](https://docs.databricks.com/aws/en/delta/selective-overwrite) · [Event log de pipelines](https://docs.databricks.com/aws/en/ldp/monitor-event-logs).
