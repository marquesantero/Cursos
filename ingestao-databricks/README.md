# Ingestão de dados no Databricks com SQL e PySpark

Acompanhe os pedidos de um marketplace fictício desde a chegada dos arquivos até a publicação da receita. Os laboratórios cobrem carga em lote, Auto Loader, validação de dados, CDC, reprocessamento e operação de jobs.

## Por onde começar

A loja enviou nove linhas e a Bronze guardou oito. Você pediria um novo envio? Abra o [guia de início](COMECE_AQUI.md) e acompanhe o pedido 1001 para descobrir o que aconteceu.

Use uma cópia do [caderno de execução](exercicios/Caderno_de_execucao.md) para registrar sua previsão antes de cada carga e conferir o resultado por pedido. O curso tem 21 módulos e 21 exercícios com gabaritos comentados.

- **PySpark.** Siga o [roteiro da trilha PySpark](documentacao/04_pyspark.md) para montar a Bronze com DataFrames, aplicar CDC na Silver e validar a Gold em SQL. O roteiro inclui Auto Loader com checkpoint e comparação dos resultados com a trilha SQL.
- **SQL.** Abra o [notebook principal](Curso_Ingestao_Databricks_SQL.ipynb) para estudar os conceitos e praticar com exemplos autocontidos. O [guia de início](COMECE_AQUI.md) conecta a teoria aos laboratórios com dados de exemplo.

## Como executar

- **Pelo Workspace.** O [roteiro Workspace](documentacao/01_workspace.md) orienta a importação dos notebooks, a preparação do ambiente e a orquestração com Lakeflow Jobs. A pasta [orquestracao_notebooks](orquestracao_notebooks/) traz um exemplo de notebook master que passa parâmetros ao notebook filho.
- **Pelo bundle.** Siga o [roteiro do bundle](documentacao/02_bundle.md) a partir desta pasta, onde fica o arquivo [databricks.yml](databricks.yml). O bundle inclui os recursos das trilhas SQL e PySpark.

Preserve a estrutura da pasta ao baixar o material. Consulte os requisitos de cada trilha antes de executar os laboratórios persistentes.

## Material de apoio

- [Dados fictícios e manifesto](dados/) — três lotes de pedidos e amostras de formatos de ingestão.
- [Operação e reprocessamento](documentacao/03_operacao.md) — falhas, retomada, backfill e limpeza.
- [Gabaritos e critérios de aceite](exercicios/Gabaritos.md) — resultados esperados e verificações de qualidade e idempotência.
