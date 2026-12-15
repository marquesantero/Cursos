# Ingestão de dados no Databricks com SQL

Abra `Curso_Ingestao_Databricks_SQL.ipynb` para estudar a teoria, executar os exemplos autocontidos e escolher o roteiro. O projeto acompanha pedidos de um marketplace fictício, da chegada dos arquivos à publicação da receita e à operação em caso de falha.

**Frente 1 no workspace.** Siga `documentacao/01_workspace.md`. Importe os notebooks de `laboratorios/`, prepare o schema e faça a primeira carga. Depois monte o DAG no Lakeflow Jobs. Se quiser testar chamadas entre notebooks, importe também `orquestracao_notebooks/`.

**Frente 2 como código.** Siga `documentacao/02_bundle.md`. `databricks.yml` é a raiz do Declarative Automation Bundle. O bundle reutiliza os mesmos notebooks SQL e inclui um job mestre, um DAG de ingestão e um pipeline declarativo opcional.

**Trilha PySpark.** Siga [Ingestão de pedidos com PySpark e SQL](documentacao/04_pyspark.md). A trilha inclui Bronze em DataFrames, Silver e CDC, Auto Loader com checkpoint e um job híbrido que publica a Gold SQL. O aceite pode comparar os dois percursos.

## Ordem prática dos laboratórios

1. Escolha o schema da sua frente. Use `curso_ingestao_ui` ou `curso_ingestao_dev` para SQL e `curso_ingestao_py_ui` ou `curso_ingestao_py_dev` para PySpark, conforme o modo de execução. Ajuste o catálogo para o nome autorizado na sua conta.
2. Prepare schema, volume e tabelas com `00_preparar_ambiente` ou o job de preparo. Em seguida, envie todos os arquivos do lote que for executar.
3. Comece com `l001` e passe pela Bronze, Silver, Gold e pelo aceite. Acione a auditoria do fluxo SQL pelo job ou informe os estados no notebook de auditoria.
4. Repita para `l002` e `l003`, conferindo cada fase. Reaplique `l002` com o aceite ainda em `l003` para demonstrar idempotência e preservar o estado mais recente.
5. Com o fluxo principal aceito, escolha as práticas de formatos, backfill, Auto Loader ou pipeline declarativo. Elas têm caminhos e requisitos próprios nos roteiros.

**Dados para praticar.** Em `dados/`, há lotes NDJSON e amostras CSV, TSV, gzip, JSON multilinha, XML, texto, Parquet, ORC e Avro. Os nomes e números são fictícios. `dados/manifesto.json` registra tamanhos e hashes. Preserve a árvore de diretórios no upload.

**Aceite.** Aplique `l001`, `l002` e `l003` nessa ordem. As receitas esperadas são 195,00, 280,00 e 230,00. Execute `50_aceite_e_operacao` e repita um lote para conferir idempotência. As saídas dos notebooks foram deixadas vazias. O material traz gabaritos de referência.

O projeto central usa serverless, Unity Catalog, Delta e SQL. Há trechos curtos de Python para publicar task values e demonstrar a chamada entre notebooks. Pipeline, conectores externos e governança avançada são tratados com requisitos próprios. Use o schema de cada frente e mantenha as origens de treinamento congeladas por lote.

- [Laboratórios de formatos e COPY INTO](documentacao/01_workspace.md#5-praticar-com-formatos-e-copy-into) mostram como enviar os arquivos pelo Catalog Explorer ou pela CLI.
- [Notebook de backfill e governança](laboratorios/90_backfill_e_governanca.ipynb) recompõe uma janela em cópia isolada após a Gold.
- `documentacao/03_operacao.md` trata falhas, reprocessamento, suporte e limpeza.
- `exercicios/Gabaritos.md` traz soluções e critérios de aceite para o projeto.
- `ferramentas/conferir_dados.py` confere hashes e calcula o gabarito esperado localmente.
