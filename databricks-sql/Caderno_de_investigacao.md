# Databricks SQL · Caderno de investigação

[Voltar ao curso](README.md) · [Abrir o notebook](Curso_Databricks_SQL.ipynb)

Faça uma cópia ou use estas perguntas em células Markdown junto das suas consultas. Anote a hipótese antes de executar. Se a saída surpreender, guarde também a primeira explicação que você deu. O que fez você mudar de ideia?

**Minha sessão** · Data ______ · Fuso ______ · Versão do motor ______ · Schema de treino ______

## 1. O que entra no fechamento?

Use uma linha por relatório. Para justificar uma diferença, identifique um pedido que entra em apenas uma das duas contagens.

| Relatório | Origem e filtro | O que uma linha representa | Previsão | Resultado | Qual pedido explica a diferença? |
|---|---|---|---:|---:|---|
| Vendas pagas | `pedidos` | | | | |
| Clientes identificados | | | | | |
| Cópia após a mudança de preço | `lab_pedidos` | | | | |
| Cópia após a reposição | `lab_pedidos` | | | | |
| Estado vigente após o CDC | `lab_pedidos_cdc` | | | | |

Escreva em duas frases o que o financeiro pode comparar. Onde uma diferença é causada pelo filtro e onde ela é causada por uma mudança dos dados?

## 2. Uma pergunta por módulo

Preencha só a linha do módulo que estiver estudando. Guarde o número da consulta e um valor ou uma chave que outra pessoa possa procurar. As perguntas acompanham os casos do sumário.

| Módulo | Pergunta para testar | Minha previsão | Evidência e conclusão |
|---|---|---|---|
| 00 | Qual pedido some se o cadastro for obrigatório? | | |
| 01 | Quem já pagou, mas tem um último pedido sem pagamento vigente? | | |
| 02 | Quando `SUM(DISTINCT valor)` deixa de funcionar? | | |
| 03 | Quantos SKUs e quantas unidades há em 1001? | | |
| 04 | Quais dois denominadores explicam a cobertura da latência? | | |
| 05 | Qual é o peso de cada canal no ticket médio da loja? | | |
| 06 | Como uma linha com dois erros muda a taxa de rejeição? | | |
| 07 | Que evidência permite preencher um dia sem vendas com zero? | | |
| 08 | O último preço legível também é a última revisão recebida? | | |
| 09 | Que pedido fora do recorte vai servir de controle? | | |
| 10 | Como distinguir um pedido pago de um registro de exclusão? | | |
| 11 | Qual ID desapareceu na consulta reescrita? | | |
| 12 | É possível deduzir o total oculto com os outros números do painel? | | |
| 13 | Em qual fechamento entra uma compra às 23h59min59,500s? | | |
| 14 | Qual política encaminha mais tickets corretamente? E quantos ficam sem resposta? | | |
| 15 | Quais movimentos explicam a variação líquida da receita? | | |

## 3. Teste de recuperação

### Um intervalo de cada vez

Registre a janela de 9.13 em termos de início inclusivo e fim exclusivo. Anote uma chave dentro e uma fora. Depois de 9.14, confira os dois sentidos da comparação.

- **Janela e fonte autorizada** ______
- **Chave dentro do período, antes e depois** ______
- **Chave fora do período, antes e depois** ______
- **Linhas só no destino / só na origem** ______ / ______
- **Uma situação em que comparar somente a soma falharia** ______

### O que o destino já sabia?

Anote recebidos e atrasados **antes** de cada `MERGE`. As views são recalculadas quando consultadas. Uma nova leitura depois da escrita pode encontrar um destino diferente.

| Passagem | Recebidos | Atrasados | Preço e sequência de 1001 após a escrita | Exclusão e sequência de 1002 | Receita ativa |
|---|---:|---:|---|---|---:|
| Primeira aplicação | | | | | |
| Repetição do lote | | | | | |
| Chegada de eventos antigos | | | | | |

O que a última passagem teria feito se o controle de versão tivesse sido apagado?

## 4. Antes de recomendar uma mudança

- **Desempenho** · Guarde o filtro, a quantidade de linhas, os bytes e arquivos lidos, o tempo de fila, o tempo de execução e a condição do cache. Aponte a consulta que provou equivalência.
- **Acesso** · Que colunas o grupo precisa ler? Que teste deve ser recusado? Registre o resultado sem expor nomes de contas ou caminhos privados.
- **IA** · Quantos tickets chegaram, quantos receberam resposta e quantos foram classificados corretamente? Qual erro merece revisão humana imediata?

Se o ambiente não permitir uma medição, escreva o que seria preciso para obtê-la. Identifique separadamente resultados observados e exemplos simulados.

## 5. Entrega do projeto

Escreva uma mensagem de até cinco linhas para o financeiro com o período, a origem, o total e os motivos das diferenças. Anexe um roteiro técnico curto para a equipe que vai repetir o fechamento.

1. Que base e quais objetos precisa preparar?
2. Como conferir a venda anônima, a entrada rejeitada e a versão excluída?
3. Qual operação pode repetir e qual exige reconstruir o estado inicial?
4. Que resultado o faria suspender a publicação?

Volte à rubrica do módulo 15. Antes de compartilhar, limpe as saídas do notebook e preserve apenas as evidências necessárias.
