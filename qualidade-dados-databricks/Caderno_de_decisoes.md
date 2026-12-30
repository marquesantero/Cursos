# Caderno de decisões da Farol

> “O total bateu. Posso publicar?”

Guarde uma cópia deste caderno ou use suas próprias notas. A cada etapa do [notebook principal](Curso_Qualidade_de_Dados_Databricks.ipynb), anote o que você decidiu, a linha que sustenta a decisão e o que ainda precisa descobrir. No fim, use essas evidências para entregar um boletim à Tesouraria.

## 1. Antes de abrir o arquivo

Escreva uma hipótese que explique dois pagamentos incorretos com o total certo. Qual consulta conseguiria derrubar sua hipótese?

**Exemplo de registro** · “Recebi dois protocolos para a mesma captura. Antes de contar duas vendas, vou comparar lote, evento, versão e conteúdo.” Esse registro já diz por onde começar a investigação.

Defina uma regra do contrato CAPTURA em linguagem que outra pessoa consiga testar.

- Quem usa essa informação e qual decisão depende dela?
- O que identifica uma linha? Qual é a unidade do valor?
- Quais registros entram na medição? O que acontece se nenhum chegar?
- Qual é a janela, o fuso e o threshold? A igualdade dispara a regra?
- Quem corrige a origem e quem tem autoridade para liberar o lote?

## 2. Plantão das 10h30

Use os módulos 1 a 5. Antes de copiar uma métrica, escreva o denominador. Para cada caso, procure a explicação mais específica que os dados permitem.

| Caso | Pergunta de investigação | Evidência e próxima ação |
| --- | --- | --- |
| A/102 | A falta de cadastro impede qual uso? | |
| A/105 e A/108 | Que diferença existe entre os dois valores nulos? | |
| A/106 | Por que um valor que passou na triagem ainda pode estar errado? | |
| B/201 e B/202 | Qual reenvio exige intervenção do produtor? | |
| B/203 e B/209 | O que se perderia juntando apenas os pares encontrados? | |
| B/204 | Quantos erros existem? Quantos eventos precisam de correção? | |
| C/301 e C/302 | Qual é o desvio por chave, com sinal? | |
| D e Z | Qual confirmação permite interpretar a ausência de linhas? | |

**Pausa** · Refaça a soma de C em duas linhas. Depois some os valores absolutos das diferenças. Se alguém chamasse esse resultado de prejuízo, qual evidência ainda faltaria?

## 3. Atualização das 11h

Complete com **6.03** e **6.10**. Mantenha a fotografia do prazo mesmo depois de conhecer as correções.

| Medida | Às 10h30 UTC | Às 11h UTC |
| --- | ---: | ---: |
| Lotes aptos e agendados | | |
| Valor prometido | | |
| Valor que confere por evento | | |
| Valor que pode seguir em lotes inteiros | | |
| Valor que confere e ainda aguarda o lote | | |
| Valor previsto que ainda não confere | | |

Confira se as três últimas parcelas recompõem a promessa. Explique por que o horário da primeira tentativa de A/106 e o da versão válida servem a métricas diferentes. A aptidão do lote prova que o consumidor já recebeu os dados?

## 4. Reunião de custos

Agora a unidade muda. O módulo 7 avalia **10 mil casos individuais** de outro serviço. Os custos são hipóteses mensais. Registre primeiro sua escolha intuitiva e depois preencha as contas.

| Parcela | LIVRE | FOCAL | AMPLA |
| --- | ---: | ---: | ---: |
| Casos enviados à fila | | | |
| Casos legítimos retidos | | | |
| Defeitos que escaparam | | | |
| Manutenção e processamento | | | |
| Triagem | | | |
| Atrito com os clientes | | | |
| Dano residual | | | |
| Total mensal | | | |
| Diferença em relação a FOCAL | | | |

- Ao sair de LIVRE, quanto dano você estima evitar? Quanto custa obter essa redução?
- Ao passar de FOCAL a AMPLA, quanto custa encontrar os defeitos adicionais? Em que ponto as alternativas empatam?
- Com 120 vagas e no máximo 50 escapes, o que você levaria à reunião? Qual hipótese precisaria revisar para propor uma quarta opção?
- Como descobriria o número de escapes se só tivesse acesso aos casos encaminhados?

Não some as economias de duas trocas alternativas. Ambas usam o mesmo mês de referência. Identifique a política de partida em cada recomendação.

## 5. Prove que o controle funciona

Nos módulos 8 a 12, registre um teste que passou e um defeito que ele realmente detectou. Use uma cópia ou uma CTE para simular falhas.

| Ensaio | Previsão | Resultado observado e decisão |
| --- | --- | --- |
| 8.02 · Trocar `>` por `>=` aos 900 segundos | | |
| 8.08 · Repetir uma chave e omitir outra | | |
| 9.04 e 9.05 · Repetir a escrita da mesma edição | | |
| 10.09a · Selecionar um threshold nos primeiros 12 dias | | |
| 10.10 · Avaliar a escolha nos seis dias reservados | | |
| 11.10 · Converter falhas de expectativas em casos únicos | | |
| 12.11 · Interromper parte da medição | | |

Antes de abrir **10.10**, registre o threshold escolhido, o custo assumido por incidente perdido e a capacidade da fila. Depois, compare os períodos em reais por dia. O que faria você trocar a regra? Que novos dados usaria para avaliar a troca?

Se fizer o [laboratório PySpark](Laboratorios_Qualidade_PySpark.ipynb), registre ainda qual grupo ficou desatualizado na auditoria parcial e qual janela precisa de reconciliação. Separe uma hipótese sobre streaming de um resultado observado na execução.

## 6. Boletim das 11h20

Aplique os exercícios 31 a 34 depois de ler a autorização de substituição integral. Use um registro por cenário.

| Evidência | B-02 original | B-02 com alteração | B-03 sem encerramento |
| --- | --- | --- | --- |
| Eventos distintos e total | | | |
| Chaves divergentes e valores | | | |
| Encerramentos da remessa até o corte | | | |
| Decisão e motivo | | | |

**Mensagem para a Tesouraria** · Resuma a decisão em até quatro frases. Informe o horário, a remessa, o valor, quem pode autorizar a publicação e o que continua pendente. Explique o efeito de tornar obrigatório o cadastro de visitante sem revelar dados individuais.

**Evidência para Operações** · Anexe as consultas que reproduzem a comparação, o defeito injetado, a prova de que o histórico anterior foi preservado e o responsável pelo próximo passo. Registre separadamente o que precisa de retenção restrita.

Confira a rubrica de **14.04**. Antes de consultar os gabaritos, tente responder uma última pergunta. Se o parceiro tivesse mandado apenas uma atualização incremental, a ausência de 209 ainda seria suficiente para retirá-lo do lote?
