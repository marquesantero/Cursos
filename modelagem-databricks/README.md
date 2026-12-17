# Modelagem de dados e métricas no Databricks

O Comercial vê R$ 450 em pedidos de janeiro. O Financeiro fecha o mesmo mês com R$ 310 em caixa líquido. Neste curso, você investiga a diferença, monta um modelo dimensional e publica um fechamento que pode ser conferido até os eventos de origem.

São **9 módulos, 18 exercícios com gabarito e um projeto final**, em português. Os dados fictícios são criados pelo próprio notebook.

[**Abrir o notebook**](Curso_Modelagem_Dados_Metricas_Databricks.ipynb) · [**Baixar o arquivo .ipynb**](https://raw.githubusercontent.com/marquesantero/Cursos/main/modelagem-databricks/Curso_Modelagem_Dados_Metricas_Databricks.ipynb)

## A quem se destina

O curso começa no nível intermediário de SQL. Ajuda saber filtrar com `WHERE`, juntar tabelas com `JOIN`, agregar com `GROUP BY` e ler CTEs. Os módulos de testes e publicação avançam para views de diagnóstico, comparação de edições e `MERGE` idempotente.

## Como começar

1. Baixe o notebook e importe o `.ipynb` pelo **Workspace** do Databricks. Confira se a linguagem padrão está em **SQL**.
2. Conecte um compute compatível com Unity Catalog. No **módulo 0**, selecione um catálogo e um schema dedicado ao laboratório, no qual você possa criar tabelas e views. O notebook usa `workspace` como catálogo de exemplo.
3. Rode as células em ordem e compare as saídas com as notas de leitura. Os blocos de execução manual e os exercícios opcionais estão identificados no notebook.
4. Para montar o painel na interface, use um SQL warehouse com acesso aos objetos do curso. A prática de Metric Views também é opcional. As consultas de resumo, histórico e detalhe permitem concluir o projeto em SQL.

[Importar um notebook no Databricks](https://docs.databricks.com/aws/en/notebooks/notebook-export-import)

## Roteiro

- **Módulos 0–2.** Prepare o ambiente, confira o grão dos pedidos e itens e modele fatos, dimensões e histórico de clientes com SCD2.
- **Módulos 3–4.** Separe data do movimento e data de chegada, reconcilie o caixa de janeiro e calcule medidas na camada Gold.
- **Módulos 5–6.** Investigue divergências, publique edições auditáveis e teste a repetição da carga.
- **Módulos 7–8.** Monte o painel ou a leitura em SQL. No projeto final, explique por que um estorno tardio alterou o fechamento de fevereiro.
