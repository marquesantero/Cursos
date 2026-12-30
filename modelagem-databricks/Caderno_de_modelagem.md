# Caderno de modelagem

> “O Comercial fechou janeiro com R$ 450 em pedidos. O Financeiro mostrou R$ 310 em caixa. Faltaram R$ 140?”

Guarde uma cópia deste arquivo ou use as perguntas no seu próprio caderno. O [notebook](Curso_Modelagem_Dados_Metricas_Databricks.ipynb) contém todos os dados e consultas. Você pode anotar só uma linha por descoberta. No projeto, essas anotações vão ajudar a separar o que você comprovou do que ainda precisa investigar.

## Antes da primeira consulta

- Minha primeira hipótese para os R$ 140 é…
- Outra explicação possível seria…
- Eu descartaria a primeira se encontrasse…

**Exemplo de anotação útil** · “Achei duas linhas para o mesmo pedido. Antes de apagar uma delas, vou comparar o ID do item e o ID da captura.” Isso já indica a próxima consulta. “Tem duplicidade” ainda deixa em aberto o que se repetiu.

## 1. Siga um pedido do início ao fim

Nos módulos 0 a 3, acompanhe o pedido **1002**. Preencha cada linha quando chegar à etapa indicada.

| Etapa | O que guardar | Minha evidência |
| --- | --- | --- |
| 0.03 | Data, canal e total do pedido | |
| 1.03 | IDs dos itens e conta que recompõe o total | |
| 2.05 | UF na compra e versão do cliente usada | |
| 3.04a | IDs e valores das capturas, mês em que entraram no caixa | |
| 3.07 | Efeito desse pedido na diferença de janeiro | |

Desenhe os pares de item e captura que apareceram em **3.04a**. Risque os pares que você não consegue provar com os dados. É possível afirmar que uma parcela pagou um produto específico só porque os dois valores coincidem?

## 2. Deixe o contrato pronto para outra pessoa usar

Escreva as regras após **1.04**, **3.08** e **4.01**. Teste cada regra com uma linha que possa gerar dúvida.

| Decisão | Valor comercial | Caixa líquido | Ticket capturado |
| --- | --- | --- | --- |
| Quem usa a métrica e para quê? | | | |
| Que registro entra uma vez? | | | |
| Que data determina o mês? | | | |
| Quais estados entram? Qual corte ou edição? | | | |
| Qual é a fórmula? Se houver divisão, o que conta no denominador? | | | |
| Qual caso de fronteira eu testei? | | | |

Experimente o pedido pendente 1006, o pagamento em duas partes de 1002 e o estorno E06. Antes de mudar um filtro, diga qual dos três indicadores deve mudar.

## 3. Escreva a resposta de janeiro

Use **3.07**. Preencha o ajuste com sinal positivo ou negativo e registre o pedido ou evento que sustenta o valor.

| Etapa | ID de referência | Ajuste | Subtotal |
| --- | --- | ---: | ---: |
| Valor comercial | | | R$ 450 |
| Pendente | | | |
| Capturado em outro mês | | | |
| Estorno ocorrido em janeiro | | | |
| Caixa apurado no fato | | | |
| Diferença entre a ponte e o fato | | | |

Volte às suas hipóteses iniciais. Em até três frases, explique a diferença para uma pessoa do Comercial. Se a explicação depender do nome de uma tabela, tente substituí-lo por uma compra, uma data ou uma devolução.

## 4. Descubra o que um teste deixa passar

Guarde o que aconteceu em cada caso. Inclua a evidência que permitiria localizar a falha sem examinar a base inteira.

| Experimento | O que eu esperava | O que aconteceu | Como investigar |
| --- | --- | --- | --- |
| 2.03a · Compra no dia em que a UF mudou | | | |
| 4.02b · Revisão do caixa e do ticket | | | |
| 5.03 · Repetição da mesma chave e correção do teste manual | | | |
| 5.04 · Venda atribuída ao canal errado | | | |
| 5.05 · Estorno no limite e um centavo acima | | | |

Se um total confere, que teste ainda poderia falhar? Escolha um exemplo e explique por que as duas verificações se complementam.

## 5. Reproduza fevereiro sem consultar a origem de hoje

Use os registros guardados na publicação. A comprovação de cada edição deve continuar válida depois de um replay.

| Evidência | Edição 1 | Edição 2 |
| --- | ---: | ---: |
| Cutoff exclusivo e data de publicação | | |
| Valor comercial dos pedidos do mês | | |
| Capturas de pedidos de outro mês | | |
| Capturas conferidas no detalhe | | |
| Estornos da origem | | |
| Estornos do fato | | |
| Caixa calculado na ponte | | |
| Caixa publicado | | |
| Diferença | | |
| Número de movimentos após o replay | | |

- Qual edição valia para a ata de 04/03? Qual está vigente agora?
- Que evento explica a mudança? Guarde a captura de origem, a data do movimento, a chegada, o canal e o impacto com sinal.
- O que aconteceu ao executar **6.04**? Que consulta prova que a edição original continua disponível?
- Ao alternar o mês do painel, os cartões e as linhas de detalhe continuam contando a mesma história?

## 6. Entregue a conclusão à Controladoria

Comece pela decisão. Depois aponte para o número da consulta, o mês, a edição e o corte que permitem reproduzir cada afirmação. Use os critérios de **8.02** para se avaliar.

> No dia da primeira publicação, o caixa de fevereiro era ___ . A revisão alterou o valor em ___ porque ___ . O número que deve aparecer hoje no painel é ___ . Para recuperar a posição anterior, consulte ___ .

### Lote de 06/03

Trate o desafio de **8.03** como uma proposta ainda em análise.

- **Cobrança** · Quais IDs exigem investigação? Quanto foi capturado ao todo e qual é o teto do pedido?
- **Devolução** · Qual captura sustenta o estorno? Quanto ainda podia ser devolvido naquela captura?
- **Decisão** · O que bloquear, que ajuste simular e que evidência pedir antes de liberar outra edição?
- **Preservação** · Qual valor continua publicado? Qual é apenas uma simulação? Como comprovar que a consulta preservou as duas edições?

Para encerrar, entregue suas notas a alguém que não viu o notebook. Essa pessoa conseguiria reproduzir a variação usando só as consultas indicadas e sem precisar adivinhar a edição?
