# Qualidade de dados na prática

**A loja registrou R$ 120 e R$ 80. O extrato mostra R$ 110 e R$ 90. Os dois lados somam R$ 200. Você liberaria o fechamento?**

Na Farol, uma loja fictícia, você acompanha a manhã da equipe de pagamentos. Às 10h30, precisa explicar por que uma entrega ficou retida. Às 11h, você confere as correções. Às 11h20, o parceiro pede que você aceite um arquivo substituto. Como provar que a correção resolveu o problema?

[**Baixar o notebook SQL**](https://raw.githubusercontent.com/marquesantero/Cursos/main/qualidade-dados-databricks/Curso_Qualidade_de_Dados_Databricks.ipynb) · [Ler no GitHub](Curso_Qualidade_de_Dados_Databricks.ipynb) · [Caderno de decisões](Caderno_de_decisoes.md)

**15 módulos · 15 investigações em SQL · 34 exercícios com gabaritos · 1 projeto final**

## Primeira sessão

O curso começa no SQL intermediário e avança até a operação de controles de qualidade. Ajuda saber filtrar, agrupar e fazer joins. As funções de janela aparecem nos exemplos. Você pode concluir o projeto inteiro em SQL.

1. [Importe o arquivo no Workspace do Databricks](https://docs.databricks.com/aws/en/notebooks/notebook-export-import). Confira a linguagem **SQL** e conecte um warehouse ou compute com Unity Catalog, Delta e `VARIANT`. Na Free Edition, acompanhe as [cotas de uso](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations).
2. Rode **0.02a a 0.02f** em ordem. O exemplo usa `workspace.curso_qualidade_sql` em UTC. Ajuste os nomes se necessário. Escolha um schema exclusivo com permissão para criar tabelas e views. Confira se os nomes `dq_` estão livres.
3. Antes de executar **0.03**, anote quais testes detectariam o erro da abertura. Confira sua previsão em **0.05**. Guarde a explicação para comparar com as evidências do módulo 5.

O notebook cria os próprios dados. Os demais arquivos são opcionais.

**Posso usar Executar tudo?** Sim, depois de conferir o destino. O notebook recria objetos `dq_` e reinicia o histórico de liberações em **9.01**. As demonstrações de falha, os comandos de limpeza e as práticas que exigem outro ambiente estão em blocos de texto. Para retomar outra sessão, rode **0.02a** e depois **0.02c a 0.02f**. Para repetir só a publicação, use **9.03 a 9.05**.

## Roteiro de estudo

| Módulos | O que você vai investigar |
| --- | --- |
| 0–2 · Contrato e perfil | Um lote vazio foi confirmado ou deixou de chegar? Um campo faltou ou falhou na conversão? |
| 3–5 · Identidade e conciliação | O produtor reenviou, corrigiu ou enviou valores diferentes para a mesma versão? Quais capturas conferem? |
| 6–7 · Prazo e Data Quality Tax | Quanto está liberado? Qual é o custo de deixar erros passarem e o de manter controles em excesso? |
| 8–10 · Testes, publicação e thresholds | Que defeito passa despercebido? Como repetir uma escrita e testar um threshold em dias novos? |
| 11–13 · Operação | Para onde vão os registros isolados? O monitor avaliou tudo? Quem responde pelo incidente? |
| 14 · Projeto | A nova remessa pode seguir? Como provar a decisão com um teste que preserva a soma? |

No módulo 7, você compara três políticas sobre os mesmos 10 mil casos auditados. O cálculo da **Data Quality Tax** inclui triagem, atrito com o cliente, manutenção, processamento e dano residual. Depois você varia o custo de um erro e a capacidade da equipe. Os valores são hipóteses do exercício.

Os exercícios **23, 24, 26, 27, 29, 30 e 33** incluem autocorreção. Crie sua resposta em uma view temporária e use **Ir ao teste** antes de executar a solução de referência. Os últimos quatro exercícios formam a entrega à Tesouraria.

## Laboratórios complementares

- **[PySpark](Laboratorios_Qualidade_PySpark.ipynb)** · Comece com seis linhas e investigue dois preços para o mesmo produto. Compare auditorias de dois milhões de registros e concilie janelas de eventos. Use Python com PySpark 4. A parte em lote funciona sem arquivos. Só o streaming exige um volume de teste com permissão de escrita.
- **[Pipeline Lakeflow](qualidade_pipeline.sql)** · Faça **11.02** e **11.04** no notebook para simular o roteamento. Se quiser montar o pipeline, siga **11.03** antes de limpar a tabela `dq_avaliada`. Use outro schema como destino. Confira as chaves em cada saída e a sobreposição de regras em **11.10**.
- **[Contrato como código](contrato_ci/README.md)** · Em **11.09**, teste o que muda aos 899, 900 e 901 segundos. Os cinco testes locais usam apenas a biblioteca padrão do Python 3.10 ou posterior. O job de integração com Spark via bundle é opcional.

Os laboratórios no workspace podem consumir recursos. Os exemplos e custos simulados não representam a sua fatura. As referências técnicas e conceituais estão no fim do notebook principal.

[Voltar ao catálogo de cursos](../README.md)
