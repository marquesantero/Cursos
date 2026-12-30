# Modelagem de dados e métricas no Databricks

**O Comercial fechou janeiro com R$ 450 em pedidos. O Financeiro mostrou R$ 310 em caixa. Faltaram R$ 140?**

Você vai seguir uma compra pelos itens, pelo histórico do cliente e pelos pagamentos até conseguir explicar a diferença. Em fevereiro, o desafio muda. Um estorno chega depois da publicação. Como atualizar o painel e ainda recuperar o valor que a diretoria viu na reunião?

[**Baixar o notebook**](https://raw.githubusercontent.com/marquesantero/Cursos/main/modelagem-databricks/Curso_Modelagem_Dados_Metricas_Databricks.ipynb) · [Ler no GitHub](Curso_Modelagem_Dados_Metricas_Databricks.ipynb) · [Caderno de modelagem](Caderno_de_modelagem.md)

São **9 módulos, 9 investigações em SQL, 18 exercícios com gabarito e um projeto final**. O próprio notebook cria os dados fictícios. O caderno é opcional e serve para guardar previsões, registrar evidências e preparar a entrega à Controladoria.

## O que você já precisa saber

O ponto de partida é o SQL intermediário. Ajuda saber filtrar com `WHERE`, combinar tabelas com `JOIN`, agrupar com `GROUP BY` e ler consultas com `WITH`. As funções de janela aparecem nos exemplos. Nos módulos mais avançados, você vai diagnosticar falhas por chave, comparar versões com `EXCEPT ALL` e testar a repetição de um `MERGE` em Delta Lake.

## Primeira sessão

1. [Importe o notebook no Databricks](https://docs.databricks.com/aws/en/notebooks/notebook-export-import) pelo **Workspace**, confira a linguagem **SQL** e conecte um compute com acesso ao Unity Catalog.
2. Escolha um schema exclusivo do laboratório, com permissão para criar tabelas e views. O exemplo usa `workspace.curso_modelagem_sql`. Confira o destino em **0.02** antes de gravar. O notebook recria as tabelas de trabalho e mantém o histórico de publicação.
3. Confira as quatro fontes em **0.04**. Antes de rodar **0.05**, tente explicar o que uma linha do arquivo de pagamentos representa. A resposta vai fazer diferença quando você calcular o caixa.
4. Para retomar em outra sessão, selecione novamente o catálogo e o schema. Se estiver estudando pela primeira vez, faça uma consulta de cada vez e compare o que previu com a saída.

**Executar tudo** inclui as consultas e os gabaritos SQL. O teste intencional de falha, os comandos de limpeza e as práticas em blocos de texto ficam fora da execução automática.

## Onde fazer uma pausa

| Módulos | Pergunta que você já consegue responder ao terminar |
| --- | --- |
| 0–2 · Fontes, grão e dimensões | Por que um join aumentou o total? Qual UF valia no dia da compra? |
| 3–4 · Eventos, cortes e métricas | Como os pedidos viram caixa? Por que o caixa pode mudar sem alterar o ticket? |
| 5–6 · Qualidade e publicação | O que bloqueia uma edição? Como provar que repetir a carga preservou o histórico? |
| 7–8 · Painel e projeto | Qual valor estava publicado em uma data passada? O que fazer com o lote que acabou de chegar? |

## Projeto final

Entregue o contrato das métricas, a reconciliação de fevereiro, o evento que explica a revisão e a prova de que o histórico continua disponível. Depois avalie uma possível cobrança em excesso e simule a próxima edição. O módulo 8 inclui os critérios de avaliação e um desafio com dados novos.

Você pode concluir o projeto só com SQL. Guarde o resumo de **7.01b**, o histórico de **7.02** e o detalhe de **7.04**. Para montar o AI/BI Dashboard na interface, use um SQL warehouse com acesso aos objetos do laboratório. As práticas de Metric Views são opcionais e têm requisitos próprios indicados no notebook.
