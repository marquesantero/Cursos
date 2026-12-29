# Caderno de execução da loja

[Voltar ao início](../COMECE_AQUI.md) · [Abrir o curso](../Curso_Ingestao_Databricks_SQL.ipynb)

Faça uma cópia por percurso. Preencha a previsão antes da consulta. Se o resultado surpreender, guarde os dois valores e anote a primeira linha que mudou sua explicação.

**Percurso** ______ · **Catálogo e schema** ______ · **Data** ______

## 1. A entrega chegou inteira?

Para `l001`, confira os nomes no [manifesto](../dados/manifesto.json) e os arquivos no volume. Conte as linhas por arquivo antes de gravar a Bronze.

| Parte | Linhas lidas | Textos distintos nessa parte | Qual linha merece investigação? |
|---|---:|---:|---|
| `parte_01.jsonl` | | | |
| `parte_02.jsonl` | | | |

Se o mesmo texto aparecesse uma vez em cada arquivo, o que aconteceria com a chave da Bronze? Qual teste ainda seria necessário na Silver?

## 2. Qual é a minha previsão para o fechamento?

A primeira coluna indica o lote que você vai processar. A segunda indica até qual lote os dados já devem refletir as alterações ao terminar. Guarde um identificador de tentativa diferente para cada nova execução.

| Lote | Fase no aceite | Execução | Receita prevista | Receita obtida | Pedido que explica a diferença |
|---|---|---|---:|---:|---|
| `l001` | `l001` | | | | |
| `l002` | `l002` | | | | |
| `l003` | `l003` | | | | |
| `l002` novamente | `l003` | | | | |

### O que aconteceu só com as linhas deste lote?

Leia as decisões persistidas. Some novas, replays e rejeitadas. Compare com a quantidade de linhas da Bronze **desse lote**. Ao repetir um lote, as decisões originais permanecem. Uma decisão `NOVO` persistida não significa que o replay gravou outra versão.

| Execução | Lidas na origem | Bronze do lote | NOVO | REPLAY | Rejeitadas | Motivos |
|---|---:|---:|---:|---:|---:|---|
| `l001` | | | | | | |
| `l002` | | | | | | |
| `l003` | | | | | | |
| Repetição de `l002` | | | | | | |

### Como ficou o conjunto todo?

Use o aceite do percurso. Conte as versões aceitas no histórico e as linhas atuais por pedido em separado. O estado físico mantém uma linha mesmo quando a última ação foi uma exclusão. Um pedido ativo ainda pode estar pendente, cancelado ou estornado.

| Depois de | Bronze acumulada | Rejeitadas acumuladas | Versões aceitas | Pedidos no estado físico | Ativos | Receita paga |
|---|---:|---:|---:|---:|---:|---:|
| `l001` | | | | | | |
| `l002` | | | | | | |
| `l003` | | | | | | |
| Repetição de `l002` | | | | | | |

## 3. O financeiro pediu uma explicação

- **1005** · Que preços chegaram para a versão 2? Qual versão entrou no relatório e que informação você ainda precisa pedir à loja?
- **1001** · Compare a versão antiga reenviada com a mesma versão no histórico. Qual linha mostra uma divergência? Qual valor ficou vigente?
- **1002 e 1007** · Mostre em uma conta como os dois mudaram a receita entre o segundo e o terceiro fechamento.
- **1003 e 1008** · Que evidência continuou na tabela depois de cada exclusão? Por que consultar apenas o total pago não comprova que o estado está correto?

**Resposta em até três frases para quem fecha o caixa** ______

## 4. A execução parou no meio

Use uma cópia isolada e siga a [prática de plantão](../documentacao/03_operacao.md#prática-de-plantão--o-arquivo-chegou-depois-do-fechamento). Registre o que já estava confirmado antes de repetir qualquer tarefa.

- **Lote, execução e primeira tarefa com falha** ______
- **Última gravação confirmada e consulta que a demonstra** ______
- **Tarefas a repetir e parâmetros a manter** ______
- **Total antes e depois do reparo, com uma verificação por pedido** ______
- **Decisão de publicar ou aguardar e quem precisa ser avisado** ______

## 5. Práticas complementares

Preencha apenas as que executar. Anote pelo menos uma evidência que outra pessoa consiga reproduzir.

- **COPY INTO** · Quantas linhas e quantos SKUs distintos havia antes da carga, depois de copiar os dois arquivos e depois de repetir a cópia? O que explica a diferença para `A1`?
- **Auto Loader** · Compare três leituras com o mesmo checkpoint. Em qual execução chegou o segundo arquivo? O que aconteceu na execução sem arquivos novos?
- **SQL e PySpark** · Quais schemas e fase você comparou? Houve linhas exclusivas de um dos lados? Por que comparar a receita sozinha seria insuficiente?
- **Backfill** · Qual foi a janela, incluindo o limite final exclusivo? Registre as diferenças nos dois sentidos e uma conferência fora da janela.
- **Pipeline declarativo** · Em qual atualização a regra encontrou o valor negativo? Quantas linhas foram descartadas? Onde você encontrou a evidência?

Compare sua justificativa com os [gabaritos](Gabaritos.md). Se os números coincidirem, tente explicar uma decisão usando apenas o pedido, a versão e o efeito no relatório.
