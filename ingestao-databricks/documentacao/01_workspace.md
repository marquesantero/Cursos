# Frente 1 | Workspace, notebooks SQL e Lakeflow Jobs

Comece com uma pergunta. Se um pedido não aparecer no relatório, em qual tabela você vai procurar primeiro? Ao terminar `l001`, tente seguir o pedido 1002 desde o arquivo até a Gold.

**Primeira passagem** · Faça as seções 1 e 2. Guarde as contagens no [caderno de execução](../exercicios/Caderno_de_execucao.md). As seções 3 e 4 mostram como automatizar o que você já conferiu. As demais são práticas independentes, com seus próprios pré-requisitos.

Para executar a Bronze e a Silver com DataFrames, siga o roteiro complementar de [ingestão com PySpark e SQL](04_pyspark.md).

## 1. Importar e preparar

1. Crie uma pasta de trabalho no workspace. Importe `00_preparar_ambiente`, `05_contexto_job`, `10_bronze_pedidos`, `20_silver_pedidos`, `30_gold_receita`, `40_auditoria` e `50_aceite_e_operacao`. Defina Python como linguagem padrão de `05_contexto_job` e SQL para os demais notebooks dessa lista.
2. Conecte compute de notebook serverless. O roteiro pressupõe suporte a `VARIANT`, SQL scripting e marcadores em DDL, conforme Databricks SQL ou Runtime recente equivalente a DBR 18.0+. Os casos de SQL Warehouse puro funcionam quando a linguagem padrão e cada célula são SQL. O passo de task values usa compute de notebook com Python.
3. Pelo menu de edição do notebook ou pelo controle de parâmetros, crie widgets de texto `catalogo=workspace`, `esquema=curso_ingestao_ui`. Use o catálogo autorizado no seu workspace.
4. Execute `00_preparar_ambiente` na ordem. Confirme o volume `workspace.curso_ingestao_ui.landing`. Se recebeu um schema criado pelo administrador, pule a célula de criação do schema e execute a célula seguinte, que o seleciona. Confirme as permissões para criar as tabelas e para enviar e ler os dados do volume.
5. Em Catalog Explorer, abra o volume `landing`. Crie `entrada/pedidos/l001`, `entrada/pedidos/l002` e `entrada/pedidos/l003`. Envie os arquivos que pertencem a cada diretório. Confirme nomes e tamanhos com `dados/manifesto.json`. Upload de notebooks vai para Workspace. Upload dos arquivos de origem vai para Volume.

[Importação de notebooks](https://docs.databricks.com/aws/en/notebooks/notebook-export-import) · [Arquivos em volumes](https://docs.databricks.com/aws/en/volumes/volume-files) · [Widgets](https://docs.databricks.com/aws/en/notebooks/widgets) · [Marcadores e DDL](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-parameter-marker).

## 2. Acompanhar um lote do arquivo ao relatório

Crie ou ajuste os widgets de texto `catalogo` e `esquema` em cada notebook SQL pelo controle de parâmetros. Acrescente os widgets específicos da tabela abaixo. As sessões são independentes. Rode `10`, `20`, `30` e `40`, depois `50`, primeiro com `l001`. Para cada lote seguinte, atualize `lote_id`, a pasta em `origem_path`, o identificador `execucao` da nova tentativa e a `fase` do aceite.

| Notebook | Entradas específicas depois de catálogo e schema |
|---|---|
| 10 Bronze | `lote_id=l001` e `origem_path=/Volumes/workspace/curso_ingestao_ui/landing/entrada/pedidos/l001/` |
| 20 Silver | `lote_id=l001` |
| 30 Gold | `lote_id=l001` |
| 40 Auditoria | `lote_id=l001`, `execucao=manual-001`, `estado_bronze=SUCCESS`, `estado_silver=SUCCESS`, `estado_gold=SUCCESS` |
| 50 Aceite | `fase=l001` |

Se trocar o valor de um widget, reexecute o notebook desde o início. Views temporárias usadas pelas células podem estar vinculadas aos valores anteriores. Em notebooks SQL, `:lote_id` representa um valor e `IDENTIFIER(:tabela)` representa o nome de um objeto. Prefira esses mecanismos a montar filtros com concatenação de texto.

### Antes de automatizar

Ao terminar `l001`, procure o pedido 1002 no estado atual. Ele continua ativo e pendente. Por isso aparece na quantidade de pedidos ativos do canal WEB, mas ainda não acrescenta receita. O que precisa mudar para ele entrar na soma?

Escolha se quer concluir os demais lotes manualmente ou seguir pelo job. Para continuar no mesmo schema, use o próximo lote e rode o aceite após cada execução. Para observar o fluxo todo de novo desde `l001`, use outro schema preparado e com os arquivos enviados.

## 3. Configurar o DAG no Lakeflow Jobs

O **DAG** é o desenho das dependências entre tarefas. Antes de abrir o editor, tente desenhá-lo. Quais tarefas precisam esperar a anterior terminar com sucesso? Qual precisa rodar mesmo quando há uma falha?

Crie um job chamado Ingestão Pedidos UI com concorrência máxima 1 e fila ativa. Configure três parâmetros do job: `catalogo=workspace`, `esquema=curso_ingestao_ui` e `lote_id=l001`. Adicione as tarefas abaixo, todas do tipo Notebook. Escolha serverless para reproduzir o roteiro.

| Tarefa | Notebook | Depende de | Parâmetros da tarefa |
|---|---|---|---|
| `contexto` | `05_contexto_job` | início | Parâmetros do job |
| `bronze` | `10_bronze_pedidos` | `contexto` | `origem_path = {{tasks.contexto.values.origem_path}}` |
| `silver` | `20_silver_pedidos` | `bronze` | Parâmetros do job |
| `gold` | `30_gold_receita` | `silver` | Parâmetros do job |
| `auditoria` | `40_auditoria` | `bronze`, `silver`, `gold` | Mapeamentos abaixo |

Em `auditoria`, selecione **All done** para executar depois dos estados terminais das dependências. Cadastre estes parâmetros na tarefa:

```text
execucao      = job-{{job.run_id}}
estado_bronze = {{tasks.bronze.result_state}}
estado_silver = {{tasks.silver.result_state}}
estado_gold   = {{tasks.gold.result_state}}
```

Valores do job são propagados a tarefas com parâmetros chave–valor. Em caso de colisão, a chave do job tem precedência. Por isso `origem_path` fica somente na tarefa Bronze. O workflow passa dados duráveis pelas tabelas e repassa só o caminho de entrada por task value. Em uma execução manual, use o caminho mostrado por `05_contexto_job` e preencha o widget da Bronze; a chamada a `taskValues.set` só publica o valor no contexto de Jobs. Views temporárias ficam na sessão do notebook que as criou.

Use **Run now with different parameters** para escolher `lote_id`. O job SQL termina na auditoria. Abra `50_aceite_e_operacao` separadamente no mesmo schema. Em uma carga desde o início, confira `l001`, depois `l002` e por fim `l003`. Se o schema já chegou a `l003`, preserve `fase=l003` ao repetir um lote anterior. Uma tarefa omitida ao reparar um run pode reutilizar a conclusão anterior. Se os parâmetros mudarem, verifique toda a cadeia antes de reparar para evitar combinar dados de lotes diferentes. Para outro lote, comece um run novo.

[Parâmetros de jobs](https://docs.databricks.com/aws/en/jobs/job-parameters) · [Valores dinâmicos](https://docs.databricks.com/aws/en/jobs/dynamic-value-references) · [Passagem de task values](https://docs.databricks.com/aws/en/jobs/task-values).

## 4. Comparar Run Job e notebook master

**Job master.** Crie outro job, defina `lote_id`, adicione uma tarefa do tipo Run Job apontando para Ingestão Pedidos UI e encaminhe `lote_id={{job.parameters.lote_id}}`. A tarefa filha mantém seu próprio DAG e catálogo de falhas. A interface de uma tarefa Run Job permite configurar parâmetros, mas a herança e os nomes precisam ser revisados em cada fronteira. Mantenha os nomes de catálogo e schema com os defaults do job filho neste laboratório. Evite ciclos e cadeias de mais de três níveis de tarefas Run Job.

**Notebook master.** Importe `Notebook_Master.ipynb` e `Notebook_Filho.ipynb` na mesma pasta. Execute o master após a ingestão. Ele demonstra passagem de três strings por `dbutils.notebook.run` e retorno de JSON de `dbutils.notebook.exit`. Se a prática foi no schema PySpark, informe esse mesmo schema no master. O filho consulta as decisões já persistidas. Se a importação alterar o nome do filho, ajuste o widget de caminho. Use um valor inexistente de lote para observar a verificação do master após a resposta do filho.

`%run` executa o notebook referenciado inline. Use uma célula dedicada. Esse mecanismo é útil para demonstrações e protótipos que compartilham o contexto. A documentação restringe a passagem de argumentos de widget por `%run` a notebooks conectados a cluster. Para esforços de produção, use dependências explícitas e evite esconder o DAG em inclusões inline.

[Tarefas Run Job](https://docs.databricks.com/aws/en/jobs/tasks/run-job) · [Orquestração de notebooks](https://docs.databricks.com/aws/en/notebooks/notebook-workflows).

## 5. Praticar com formatos e COPY INTO

Envie a árvore `dados/formatos/` para `landing/formatos/` no volume do schema selecionado. Use o Catalog Explorer ou, se já autenticou a CLI conforme o [roteiro do bundle](02_bundle.md), execute este comando na pasta do curso:

```bash
python3 ferramentas/enviar_dados.py --profile curso --catalogo workspace --esquema curso_ingestao_ui --grupo formatos
```

Em [06_ler_formatos](../laboratorios/06_ler_formatos.ipynb), aponte o widget `raiz` para `/Volumes/workspace/curso_ingestao_ui/landing/formatos/` ou para o caminho correspondente ao seu schema. Em [07_copy_into](../laboratorios/07_copy_into.ipynb), use os mesmos widgets `catalogo` e `esquema` do preparo. O notebook deriva o caminho da subpasta `landing/formatos/csv/`. Rode a validação, a primeira carga e a repetição do mesmo conjunto de arquivos.

## 6. Reprocessar uma janela depois da Gold

Abra [90_backfill_e_governanca](../laboratorios/90_backfill_e_governanca.ipynb) depois de publicar a Gold. Use os widgets do schema que contém sua Silver e sua Gold. O laboratório recompõe a janela em uma cópia isolada e compara os dois lados com `EXCEPT ALL`.

## 7. Adicionar a trilha declarativa opcional

O pipeline usa Unity Catalog e serverless na edição `ADVANCED` de Lakeflow, com AUTO CDC e expectations. A documentação da Free Edition prevê uma cota de um pipeline ativo por tipo. Confira a região, a cota e as permissões da sua conta antes de executar esta prática opcional. [Requisitos de pipelines serverless](https://docs.databricks.com/aws/en/ldp/serverless) · [Limites da Free Edition](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations).

Envie `dados/pipeline/pedidos/` para `landing/pipeline/pedidos/`. Para observar progresso, comece com `01_baseline.json`, execute e repita sem upload. Depois, adicione um arquivo por vez na ordem numérica e dispare uma atualização a cada adição. Aguarde a conclusão do update antes de consultar o estado. Na interface, crie um pipeline Lakeflow Spark Declarative Pipelines com destino no mesmo schema do curso ou em outro schema isolado. Use modo triggered, serverless, edição habilitada para AUTO CDC e expectations, e aponte para o arquivo `pipelines/pedidos.sql` como fonte. Você pode importá-lo como fonte SQL no workspace ou criar um arquivo SQL do pipeline com esse conteúdo. Em Configuration do pipeline defina `curso.pedidos_path` como o caminho do volume até a pasta `pedidos/` e `spark.sql.session.timeZone` como `UTC`.

O pipeline grava objetos prefixados `pl_`. Você verá a Bronze de arquivos, a tabela de eventos filtrados, o estado SCD1, o histórico SCD2 e a materialized view de receita. Em `04_expectations.json` há um valor negativo. Localize o evento na Bronze e procure a violação da expectation `contrato_pedido` nas métricas do pipeline. A trilha usa arquivos separados do laboratório batch, com uma imagem consistente por sequência. Consulte as métricas de uma atualização. Compare o total com 195,00 após o baseline, 280,00 após `02_mudancas.json` e 230,00 após `03_atrasos.json`. Depois de processar `04_expectations.json`, a receita continua em 230,00 porque a regra descarta o evento com valor negativo da saída tipada. Dentro do pipeline, evite alternar o `curso.pedidos_path` em um checkpoint existente. Para testar outra origem, crie outro pipeline ou planeje um refresh deliberado.

[Streaming tables](https://docs.databricks.com/aws/en/ldp/developer/ldp-sql-ref-create-streaming-table) · [AUTO CDC](https://docs.databricks.com/aws/en/ldp/cdc) · [Configuração de pipelines](https://docs.databricks.com/aws/en/ldp/properties).
