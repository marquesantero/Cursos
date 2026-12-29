# Operação e recuperação do fluxo de pedidos

A equipe diz que o job falhou. Antes de iniciar outra execução, descubra a última etapa que gravou dados. Se a Silver terminou e a Gold falhou, o relatório pode continuar mostrando o fechamento anterior.

1. Anote o schema, o lote, o identificador da execução e a primeira tarefa que falhou.
2. Confira o selo da Bronze, as decisões da Silver e a receita publicada. Veja as consultas do [aceite SQL](../laboratorios/50_aceite_e_operacao.ipynb).
3. Escolha o que repetir. Registre a evidência de recuperação no [caderno](../exercicios/Caderno_de_execucao.md) e confira o resultado por pedido antes de liberar o relatório.

## Contratos de execução

Separe três perguntas antes de interpretar os logs.

- **Qual entrega?** `lote_id` identifica um conjunto de arquivos. Ao repetir a entrega, mantenha o lote.
- **Qual execução?** `execucao` identifica o run. Uma nova execução do mesmo lote recebe outro identificador. Um reparo pode atualizar o registro do run original.
- **Qual versão do pedido?** `id_pedido` e `sequencia` identificam a versão. Ela pode reaparecer em outra entrega.

**O que o selo prova?** O manifesto permite conferir os bytes das amostras locais. O selo da Bronze resume os pares de arquivo e hash de linha observados na primeira leitura. Se faltar uma parte nessa hora, o selo guardará a entrega incompleta. Confira o upload antes de iniciar o job.

Em produção, combine com a origem um sinal de fechamento, caminhos imutáveis e um manifesto assinado ou versionado. Valide a primeira leitura contra esse manifesto. Garanta um escritor por schema, inclusive entre jobs diferentes. Limitar a concorrência de um job não impede outro de gravar no mesmo destino.

Perda de compute durante Bronze, Silver ou Gold pode deixar etapas anteriores confirmadas. Uma transação Delta de tabela única não cobre o DAG todo. As etapas retomam a partir de chaves persistentes. No projeto, repetir o lote reusa o selo e as decisões gravadas, e a Gold reconstrói seu snapshot após conferir que as decisões aceitas estão no ledger e que o estado corrente equivale à última versão registrada por pedido.

**Quando a rejeição bloqueia a Gold?** O item 17.01 do notebook simula um threshold de revisão de 20%. A amostra tem 3 rejeitadas em 10. Mude para 2 em 10 e confira se a igualdade também sinaliza `REVISAR`. O exemplo seguinte usa 35% para mostrar o efeito da escolha do denominador. O job do laboratório não aplica esse alerta automaticamente. Ele bloqueia a Gold se o lote estiver ausente, se a Silver estiver incompleta ou se nenhuma linha tiver sido aceita. Também confere o ledger e o estado atual antes de publicar.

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

## Prática de plantão · O arquivo chegou depois do fechamento

A loja enviou mais uma venda de R$ 9,00 depois de fechar `l002`. Você consegue provar que a tentativa de incluir essa venda não mudou o relatório? Faça esta prática apenas em uma cópia de treino.

### Primeiro, registre um fechamento confiável

1. Prepare um schema exclusivo, por exemplo `curso_ingestao_incidente` no SQL ou `curso_ingestao_py_incidente` no PySpark. Use o volume desse schema e uma cópia do job com os parâmetros de treino. Confira também `origem_path` se a execução for manual.
2. Envie apenas as pastas originais de `l001` e `l002` para `landing/entrada/pedidos/` nesse volume. Processe os dois lotes em ordem. Execute o aceite em `l002`.
3. Em uma sessão SQL com o catálogo e o schema da cópia selecionados, execute as consultas a seguir. Confira a primeira linha de saída antes de continuar.

```sql
SELECT current_catalog() AS catalogo, current_schema() AS esquema;

SELECT lote_id, arquivos, linhas_lidas, assinatura
FROM controle_lotes
WHERE lote_id = 'l002';

SELECT COUNT(*) AS linhas_do_lote
FROM bronze_pedidos
WHERE lote_id = 'l002';

SELECT SUM(receita_paga) AS receita_publicada
FROM gold_receita_diaria;
```

Guarde a assinatura, a contagem e a receita no caderno. Se o resultado já não coincidir com a segunda fase, investigue antes de simular a falha.

### Depois, altere a cópia do lote

Copie [adicao_proibida.jsonl](../dados/incidentes/alteracao_l002/adicao_proibida.jsonl) para a pasta `landing/entrada/pedidos/l002/` **do volume de teste**. Mantenha os arquivos originais. Execute `l002` outra vez com os mesmos parâmetros de entrada.

O arquivo traz o pedido 9900. A venda tem chave e preço válidos. Por que uma conferência feita antes de abrir o JSON deveria interromper o fluxo?

Procure a falha na Bronze, na comparação com o selo. No job SQL, confira também os estados das tarefas na auditoria. Se a carga passar, interrompa o teste e confira o destino, o nome do arquivo e se o primeiro fechamento realmente registrou um selo. Execute de novo as consultas anteriores. As três medidas devem permanecer iguais.

### Por fim, teste a recuperação

Retire somente a cópia adicional do volume de teste. Confira as partes originais com o manifesto. Repare o run a partir da Bronze ou, na execução manual, recomece a Bronze e prossiga até o aceite. Mantenha `fase=l002`, pois este ambiente recebeu apenas os dois primeiros lotes.

O que prova a recuperação? A assinatura coincide com a primeira, a Bronze continua com oito linhas de `l002`, o aceite passa e a receita continua em R$ 280,00. Para receber a venda de verdade, solicite uma entrega nova à loja. Guarde os arquivos do curso como estão.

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
