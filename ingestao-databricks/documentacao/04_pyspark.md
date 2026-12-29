# Ingestão de pedidos com PySpark e SQL

Comece pelas duas primeiras células de código de [10_bronze_batch_pyspark](../laboratorios/pyspark/10_bronze_batch_pyspark.ipynb). Elas só precisam de uma sessão Spark. O pedido 1001 passou duas vezes pelo filtro. Qual expressão mostra que as duas entregas têm o mesmo valor?

Depois, prepare o ambiente da seção 2 ou 3. Se você já fez o percurso SQL, reserve outro schema e mantenha o [caderno de execução](../exercicios/Caderno_de_execucao.md) dos dois percursos lado a lado. Se começou por aqui, deixe `esquema_sql` vazio.

A trilha usa os mesmos arquivos e o mesmo contrato do curso. O lote é imutável, a Bronze guarda o texto bruto, a Silver registra uma decisão por linha e o ledger guarda uma imagem por pedido e sequência. A Gold calcula receita só para pedidos ativos e pagos.

## 1. Primeiro contato com DataFrames

Volte a esta lista quando encontrar uma expressão nova. Na Silver, compare a decisão do pedido 1005 em `20_silver_cdc_pyspark` com a de `20_silver_pedidos`. Para uma prática híbrida, a Bronze SQL também pode alimentar a Silver PySpark no mesmo schema de treino.

- `select` e `withColumn` descrevem projeções e novas colunas. `where` filtra linhas e `join` cruza DataFrames.
- `groupBy(...).agg(...)` conta imagens distintas por versão. `Window.partitionBy(...).orderBy(...)` escolhe uma linha dentro de cada chave com ordem explícita.
- `count`, `first` e `show` disparam execução. Neste laboratório, `first` traz apenas a linha agregada do selo ao driver.
- `merge_dataframe` grava só as mudanças necessárias. No modo `sql`, a fonte já está pronta em um DataFrame e passa por uma view temporária para o MERGE. No modo `delta_api`, o DataFrame é passado a `DeltaTable.merge` diretamente.

Use um notebook Python com compute Databricks recente com suporte a PySpark 4, VARIANT e Delta. A rota serverless usa `motor_merge=sql` por padrão. Para a alternativa `delta_api`, use compute com suporte a `delta.tables.DeltaTable.forName` e `merge`. No serverless, confirme as APIs compatíveis com Spark Connect para o seu ambiente antes de trocar o motor. O notebook verifica o acesso à API antes de gravar. [Funções PySpark](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/functions.html) · [MERGE em Delta](https://docs.databricks.com/aws/en/delta/tutorial) · [Serverless](https://docs.databricks.com/aws/en/compute/serverless/limitations).

## 2. Rodar no Workspace

1. Importe a pasta `laboratorios/pyspark/` e os notebooks SQL `00_preparar_ambiente` e `30_gold_receita`. Preserve as linguagens padrão. Para usar Bronze SQL na primeira comparação, importe também `10_bronze_pedidos`.
2. Prepare `workspace.curso_ingestao_py_ui` com `00_preparar_ambiente`. Ajuste o catálogo para o que a sua conta permite. Envie os mesmos lotes de `dados/entrada/pedidos/` ao volume `landing`, seguindo o [roteiro Workspace](01_workspace.md). O schema deve começar com `curso_ingestao_py`. Use um schema exclusivo para cada experiência e um escritor por vez.
3. Em cada notebook use o mesmo catálogo e schema. Execute `10_bronze_batch_pyspark`, `20_silver_cdc_pyspark`, `30_gold_receita` e `50_aceite_pyspark` em ordem. Os três primeiros recebem `lote_id`. O aceite detecta a fase esperada pelo maior lote selado ou aceita `fase` explícita.
4. Faça uma passagem completa com `l001`, depois `l002` e, por fim, `l003`. Confira o aceite após cada lote. Para usar a Bronze SQL, informe também `origem_path` com o caminho da pasta do lote e barra final.
5. No Lakeflow Jobs, crie um DAG com quatro tarefas Notebook e as mesmas dependências. Configure os parâmetros do job `catalogo`, `esquema`, `lote_id`, `fase=auto` e `motor_merge=sql`. Para comparar dois fluxos em Jobs, acrescente `esquema_sql` com o nome do schema SQL de laboratório já na mesma fase. Defina concorrência máxima 1 e mantenha a fila ativa. Para um job master, use uma tarefa **Run Job** que passe `lote_id={{job.parameters.lote_id}}` ao DAG filho.

O exemplo de notebook master e notebook filho do [roteiro Workspace](01_workspace.md) continua servindo para estudar `dbutils.notebook.run`. Na rota por DAG, cada tarefa recebe parâmetros do job e lê tabelas persistentes no Unity Catalog. Os DataFrames e views temporárias ficam na sessão que os criou.

## 3. Rodar o mesmo DAG pelo bundle

Use a autenticação do [roteiro do bundle](02_bundle.md). O target `dev` define `curso_ingestao_py_dev`, e `homolog` define `curso_ingestao_py_homolog`. O catálogo padrão é `workspace`.

```bash
databricks bundle validate -t dev --profile curso
databricks bundle deploy -t dev --profile curso
databricks bundle run -t dev --profile curso preparar_ingestao_pyspark
python3 ferramentas/enviar_dados.py --profile curso --catalogo workspace --esquema curso_ingestao_py_dev --grupo entrada
```

Confira os arquivos no volume. Execute uma linha por vez e abra a tarefa `aceite` antes de avançar. O terceiro comando chama o job master. Para o teste de replay, repita a segunda linha só depois de conferir a terceira.

```bash
databricks bundle run -t dev --profile curso --params lote_id=l001 ingestao_pedidos_pyspark
databricks bundle run -t dev --profile curso --params lote_id=l002 ingestao_pedidos_pyspark
databricks bundle run -t dev --profile curso --params lote_id=l003 master_ingestao_pyspark
```

O job master encaminha o lote e o filho mantém seus próprios parâmetros de catálogo, schema e motor de escrita. Para comparar com a trilha SQL no mesmo catálogo, passe os dois parâmetros separados por vírgula, como em `databricks bundle run -t dev --profile curso --params lote_id=l003,esquema_sql=curso_ingestao_dev ingestao_pedidos_pyspark`. Os dois schemas precisam estar na mesma fase. Para mudar o schema PySpark no deploy, configure a variável de bundle `esquema_pyspark` e use o mesmo nome no upload. [Parâmetros de jobs em bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/job-parameters).

## 4. Cinco verificações de aceite

1. **Reconciliação.** A receita dos pedidos ativos e pagos passa de R$ 195,00 para R$ 280,00 e depois cai para R$ 230,00. Os três valores são fotografias do estado atual. Somá-los contaria vendas mais de uma vez. Confira também 8, 16 e 23 linhas Bronze acumuladas e 3, 6 e 7 rejeitadas. Uma soma correta pode esconder perdas compensadas.
2. **Paridade.** Se você executou o percurso SQL até a mesma fase, preencha `esquema_sql` em `50_aceite_pyspark`. A comparação usa `exceptAll` nos dois sentidos para conferir estado, versões, Gold e a decisão de cada linha, identificada pelo lote, nome de arquivo e hash. O caminho completo e os timestamps operacionais ficam fora da comparação do contrato. No lote l002, confirme duas decisões de conflito no lote para 1005/2 e uma decisão de replay. No l003, confirme o conflito histórico de 1001/1.
3. **Reparo.** Em schema descartável, complete l001 e carregue a Bronze de l002. Na Silver PySpark de l002, execute somente até a seção 03, que grava as decisões. Em uma sessão separada, tente executar a Gold de l002 e observe o bloqueio. Em seguida execute a Silver inteira com o mesmo lote. Recalcule a Gold e confira o aceite l002.
4. **Replay.** Depois de l003, reaplique l002 e rode o aceite com `fase=l003`. A receita fica em 230,00. Os tombstones 1003/2 e 1008/1 continuam no estado. A publicação Gold depende da validação da Silver.
5. **Incidente na origem.** Em um schema descartável, use a amostra de incidente para alterar um lote selado conforme o [roteiro de operação](03_operacao.md). A próxima Bronze deve rejeitar a alteração. Use uma nova identidade de entrega para uma correção deliberada da origem.

## 5. Auto Loader com checkpoint

Use o notebook `15_autoloader_pyspark` ou o job `autoloader_pyspark`. No volume do schema PySpark, crie `streaming/demo/entrada/` e publique só `l001/parte_01.jsonl`. Rode uma vez, repita sem publicar e depois faça outro run após adicionar `l001/parte_02.jsonl`. O total esperado é 7 → 7 → 9 linhas físicas. No bundle, rode `databricks bundle run -t dev --profile curso autoloader_pyspark` após cada etapa de upload.

O experimento usa um destino exclusivo `py_stream_demo` e um checkpoint no volume. O valor `experimento` muda origem, destino e checkpoint juntos. Isso permite testar recuperação sem reaproveitar o checkpoint de uma fonte diferente. Para encerrar a prática, pare o job antes de limpar os objetos e o diretório desse experimento. [Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader) · [Streaming serverless](https://docs.databricks.com/aws/en/compute/serverless/streaming).

**Exercício.** Publique uma cópia da parte 01 com outro nome no experimento descartável. O que muda na Bronze de streaming? Onde a chave de negócio precisa ser validada?

**Gabarito.** A cópia com outro caminho é um arquivo novo. Ela adiciona linhas à Bronze apesar do checkpoint. Na Silver, valide versão e imagem por pedido, com a política explícita para replay e conflito. Para inspecionar somente as cópias exatas, compare os hashes das linhas e os caminhos dos arquivos.
