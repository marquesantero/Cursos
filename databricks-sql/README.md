# Databricks SQL na prática

O financeiro fechou as vendas em **R$ 780,00**. O painel de clientes mostra **R$ 740,00**. Você consegue explicar a diferença com um único pedido?

Nesse curso avançado, você acompanha uma loja fictícia da primeira consulta à recuperação de uma tabela Delta. São **16 módulos, 25 exercícios comentados e um projeto final**. Cada módulo traz uma investigação que você pode executar no Databricks.

[**Ler o notebook**](Curso_Databricks_SQL.ipynb) · [**Baixar o .ipynb**](https://raw.githubusercontent.com/marquesantero/Cursos/main/databricks-sql/Curso_Databricks_SQL.ipynb) · [**Caderno de investigação**](Caderno_de_investigacao.md)

## Antes de começar

O curso pressupõe que você já escreve consultas com `SELECT`, `WHERE`, `JOIN`, `GROUP BY` e CTEs e conhece a ideia de função de janela. Reserve de 60 a 80 horas se fizer todos os laboratórios e o projeto. Para estudar um assunto específico, use o sumário do notebook.

1. Baixe o arquivo e importe em **Workspace → Import**. Selecione SQL como linguagem e conecte o compute.
2. Execute **0.01 a 0.12** na mesma sessão. Em 0.08, procure quatro confirmações com `OK`. Se a sessão terminar, recrie as views.
3. Faça uma previsão antes de executar cada caso. Use o [caderno](Caderno_de_investigacao.md) para registrar como você chegou à resposta. Cada exercício tem um link para a solução e outro para voltar.
4. **Antes de executar o notebook inteiro**, confira o catálogo e o schema em **0.13 a 0.15**. Use um destino exclusivo de treino. Os laboratórios recriam tabelas com prefixo `lab_`.

## Escolha o percurso

- **Análise de dados** · Comece pelos módulos 0 a 7. Depois compare as métricas de clientes e vendas em 15.01 e 15.02.
- **Engenharia de dados** · Continue pelos módulos 8 a 13. Você vai acompanhar uma correção de preço, repetir um lote e testar uma exclusão diante de eventos atrasados.
- **Avaliação de IA** · Execute 14.03 a 14.05 e compare duas políticas de resposta com tickets simulados. Os modelos de inferência são opcionais.
- **Projeto completo** · Reúna as evidências dos laboratórios no módulo 15 e explique o fechamento para quem vai operar o fluxo.

O notebook inclui a base sintética. Para praticar a leitura de arquivos em 8.00, você também pode baixar [arquivo_A.csv](dados/pedidos/arquivo_A.csv) e [arquivo_B.csv](dados/pedidos/arquivo_B.csv). Os dois exemplos estão reproduzidos no próprio notebook.

## Para consultar durante o trabalho

| Dúvida | Onde procurar |
|---|---|
| Por que o total aumentou depois do join? | 2.07 e o teste com dois pedidos de mesmo preço |
| A lista de itens está vazia ou não chegou? | 3.01 a 3.04 |
| Uma rejeição com dois motivos conta duas vezes? | 6.07 a 6.10 e o teste do threshold |
| Como evitar que o mesmo pedido entre por dois arquivos? | 8.06 a 8.10 e exercício 16 |
| A reposição alterou dados fora do período? | 9.13 e 9.14 |
| Um evento antigo pode reabrir uma venda excluída? | 10.04 a 10.12 e exercício 20 |
| A consulta ficou mais rápida porque perdeu linhas? | 11.01, 11.07 e a comparação por ID |
| Como explicar a diferença entre a venda inicial e o estado atual? | Caso final do módulo 15 e G.20d |

A disponibilidade dos recursos varia com o compute, a edição e as permissões. Os modelos em Markdown ficam fora de **Executar tudo**. Confira os requisitos antes de usar volumes, serviços de IA ou comandos administrativos. Não compartilhe saídas com dados do workspace.

[Importação de notebooks](https://docs.databricks.com/aws/en/notebooks/notebook-export-import) · [Limitações da Free Edition](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations)
