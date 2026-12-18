# Qualidade de dados na prática

A loja registrou dois pagamentos de R$ 120 e R$ 80. O extrato mostra R$ 110 e R$ 90. Os dois lados somam R$ 200. Você liberaria a conciliação?

Neste curso, você investiga o que aconteceu com cada pagamento e decide quando publicar, avisar a equipe ou bloquear uma entrega. No caminho, calcula a **Data Quality Tax** para comparar quanto custa deixar um erro passar e quanto custa manter controles em excesso.

**[Comece pelo notebook principal de Databricks SQL](Curso_Qualidade_de_Dados_Databricks.ipynb)** · 15 módulos, 34 exercícios com soluções comentadas e um projeto final.

## Como começar

O curso vai do nível intermediário ao avançado. Você precisa saber ler um `SELECT`, agrupar linhas e fazer `JOIN`. O notebook apresenta as funções de janela e as regras de qualidade à medida que você precisa delas.

1. Baixe o arquivo `.ipynb` pelo botão **Download raw file** no GitHub. [Importe o notebook no Workspace do Databricks](https://docs.databricks.com/aws/en/notebooks/notebook-export-import) e confirme que a linguagem é **SQL**. O próprio notebook gera os dados fictícios para a trilha principal.
2. Conecte um SQL warehouse ou compute compatível com Unity Catalog, Delta e `VARIANT`. Na Free Edition, comece pelo warehouse disponível e acompanhe as [cotas de uso](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations).
3. Execute **0.02a a 0.02f** em ordem. O destino padrão é `workspace.curso_qualidade_sql`, com fuso UTC. Use um schema exclusivo, com permissão para criar tabelas e views. Se precisar usar outro catálogo ou schema, ajuste a preparação antes de prosseguir. Confira se os nomes `dq_*` estão livres.
4. Rode **0.03**. O resultado esperado é `true`, `2` e `20`. Os totais conferem, mas os dois pagamentos divergem. Os R$ 20 representam a soma das diferenças absolutas. Para saber se houve prejuízo, você ainda precisa investigar como esses dados foram usados.

**Posso usar Run all?** Sim, depois de conferir o destino. O notebook recria objetos `dq_` e reinicia o histórico de liberações em **9.01**. Para continuar de onde parou, execute **0.02a** e depois **0.02c a 0.02f**. A limpeza ao final é opcional. Os exemplos que exigem outro ambiente ou provocam falhas de propósito ficam em Markdown.

## Roteiro de estudo e consulta

- **Módulos 0 a 5** · Defina o contrato, investigue registros ausentes, duplicados e corrigidos e concilie cada pagamento com o extrato.
- **Módulos 6 e 7** · Defina thresholds, avalie atrasos e compare o custo de três políticas de controle sobre os mesmos dados.
- **Módulos 8 a 10** · Injete defeitos para testar as regras, repita uma publicação em Delta e faça o backtest de thresholds com dados históricos.
- **Módulos 11 a 13** · Simule o tratamento de violações no Lakeflow, investigue anomalias e monte uma resposta a incidentes.
- **Módulo 14** · Decida se uma remessa pode ser publicada e demonstre que sua solução detecta alterações que preservam a soma. As resoluções comentadas e o guia de consulta ficam no fim do notebook.

## Laboratórios opcionais

Escolha o laboratório conforme a prática que deseja aprofundar. Os três podem ficar para depois da trilha principal.

- **[PySpark](Laboratorios_Qualidade_PySpark.ipynb)** · Importe este notebook independente em compute Python com PySpark 4. Comece com seis produtos e compare auditorias completas e incrementais em um catálogo de dois milhões de itens. A prática de Structured Streaming usa um volume de teste com permissão de escrita.
- **[Pipeline Lakeflow](qualidade_pipeline.sql)** · Siga o item **11.03** antes de limpar o notebook principal. Use a tabela `dq_avaliada` como origem e outro schema como destino. Confira as permissões e a edição do pipeline. Com os dados do exemplo, espere 14 registros observados, 8 candidatos e 6 isolados.
- **[Contrato como código](contrato_ci/README.md)** · No item **11.09**, teste o que acontece aos 899, 900 e 901 segundos de atraso. Os cinco testes locais usam Python 3.10 ou superior. O guia também mostra como executar a verificação com Spark em um job de desenvolvimento via bundle.

Os laboratórios no workspace podem consumir recursos adicionais. Os dados são sintéticos e as referências técnicas e conceituais estão no notebook principal.

[Voltar ao catálogo de cursos](../README.md)
