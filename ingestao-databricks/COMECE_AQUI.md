# Ingestão de dados no Databricks com SQL e PySpark

A loja enviou nove linhas. A primeira tabela tem oito. Um pedido reaparece com outro preço e, dois dias depois, uma venda antiga volta a entrar no arquivo. Como fechar a receita sem perder uma venda nem cobrar duas vezes?

Abra o [notebook do curso](Curso_Ingestao_Databricks_SQL.ipynb). Na primeira consulta, você já consegue investigar parte do problema com três linhas de exemplo.

## O que abrir primeiro

- **Para estudar os exemplos**, importe o notebook do curso no Databricks e mantenha SQL como linguagem padrão. As consultas usam amostras do próprio notebook. Os blocos de código em Markdown mostram como aplicar a ideia em outro ambiente.
- **Para construir o fluxo**, baixe a pasta inteira e mantenha os subdiretórios. Abra uma cópia do [caderno de execução](exercicios/Caderno_de_execucao.md) para anotar previsões, resultados e decisões. No módulo 02, prepare um schema de treino e o volume.
- **Para acompanhar com segurança**, você precisa saber filtrar, agrupar e cruzar tabelas em SQL. A trilha PySpark também pressupõe funções, listas e condições em Python. O módulo 00 explica os recursos necessários no workspace. Verifique as permissões e o compute disponível antes de criar ou iniciar um job.

## Escolha como fazer a primeira carga

Se for sua primeira ingestão, siga o [roteiro do Workspace](documentacao/01_workspace.md) em SQL. Pare depois do primeiro lote e abra as tabelas. Saber onde uma linha deixou de entrar na receita ajuda a entender o que cada tarefa do job faz.

Você pode executar os mesmos pedidos de outras formas.

- O [roteiro do bundle](documentacao/02_bundle.md) mostra como configurar e executar os jobs pelo terminal. Ele usa os notebooks do Workspace em outro schema.
- A [trilha PySpark](documentacao/04_pyspark.md) implementa a leitura e as decisões com DataFrames. O cálculo da receita continua em SQL. Você pode seguir essa trilha pela interface ou pelo bundle.

Use um schema por percurso. Se quiser comparar SQL e PySpark, faça a comparação depois que os dois tiverem processado os mesmos lotes.

## Em que momento usar cada laboratório

1. **Módulos 00 e 01** · Identifique o que cada linha representa. Escolha como a loja vai avisar que acabou de enviar o lote.
2. **Módulos 02 a 05** · Prepare o ambiente e envie as duas partes de `l001`. Confira a leitura antes de gravar a Bronze. Se quiser praticar com CSV, XML ou Parquet, abra o [laboratório de formatos e COPY INTO](documentacao/01_workspace.md#5-praticar-com-formatos-e-copy-into). Ele usa arquivos próprios.
3. **Módulos 06 a 09** · Classifique as linhas na Silver. Feche a Gold, que é a tabela usada no relatório, e confira o primeiro aceite. Depois faça o mesmo percurso com `l002` e `l003`, um de cada vez.
4. **Módulos 10 a 13** · Passe parâmetros entre tarefas e compare os dois tipos de master. Se você já fechou os três lotes, use um schema novo para observar a evolução desde o início ou trate a execução como uma repetição.
5. **Módulos 14 a 16** · Investigue como detectar mudanças em arquivos, snapshots e eventos. O Auto Loader e o pipeline declarativo têm entradas separadas e requisitos próprios.
6. **Módulos 17 a 20** · Simule uma falha em uma cópia de treino, repare a execução e justifique a decisão de publicar. Consulte o [roteiro de operação](documentacao/03_operacao.md) para planejar o teste e a limpeza.

**Última prova.** Depois de `l003`, reaplique `l002`. O lote executado é `l002` e a fase esperada continua sendo `l003`. Compare o histórico, os pedidos ativos e a receita. Qual venda poderia ter voltado por engano?

## Para consultar durante a prática

[Dados e instruções de envio](dados/LEIA-ME.md) · [Caderno de execução](exercicios/Caderno_de_execucao.md) · [Gabaritos comentados](exercicios/Gabaritos.md)

Para conferir os arquivos localmente, execute `python3 ferramentas/conferir_dados.py` na pasta do curso. O script também mostra os resultados esperados dos três lotes. Se quiser testar sua previsão primeiro, deixe essa parte para a conferência.

Se um link relativo não abrir no Databricks, procure o arquivo na pasta que você baixou. Os notebooks vêm sem saídas salvas. Cada resultado que aparecer durante a execução será do seu ambiente.
