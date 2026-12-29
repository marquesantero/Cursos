# Gabaritos comentados

[Notebook do curso](../Curso_Ingestao_Databricks_SQL.ipynb) · [Caderno de execução](Caderno_de_execucao.md)

Confira sua justificativa antes de comparar o total. As consultas de apoio pressupõem o catálogo e o schema do laboratório selecionados.

## Solução 01 · Ambiente e permissões

Com o catálogo `workspace`, use `curso_ingestao_ui` e `curso_ingestao_dev`. Veja onde a sessão aponta com `SELECT current_catalog(), current_schema(), current_version()`. Confira também o target resolvido e os parâmetros do job. A sessão do editor não determina sozinha o destino do job.

A tarefa `05_contexto_job` publica o caminho em Python. Os notebooks master e filho opcionais também usam Python. Bronze, Silver, Gold, auditoria e aceite do percurso SQL usam SQL.

## Solução 02 · Escolha da abordagem

Para os 50 CSVs mensais, eu perguntaria se existe um manifesto de fechamento. Com arquivos imutáveis, `COPY INTO` ajuda a evitar releitura. Se for preciso controlar o lote como unidade, `READ_FILES` com selo é outra opção.

Milhões de eventos podem chegar em poucos arquivos ou em milhares deles. Eu mediria essa distribuição, a frequência e o atraso tolerável. Para arquivos contínuos, estudaria Auto Loader com checkpoint. Para uma fila, verificaria offsets. Nos dois casos, exijo uma chave de negócio e origem retida pelo tempo necessário para recuperar uma falha.

## Solução 03 · Privilégios mínimos

As identidades precisam de `USE CATALOG` e `USE SCHEMA` nos respectivos destinos. Para quem envia, conceda `WRITE VOLUME` e a leitura necessária à conferência. Para o job, `READ VOLUME`, acesso aos notebooks, leitura e `MODIFY` nas tabelas que atualiza. Separe `CREATE TABLE` e `CREATE VOLUME` quando outra identidade provisiona os objetos.

O analista lê a view autorizada com `SELECT`. Teste também se o grupo consegue abrir a quarentena ou o arquivo bruto por herança. Se conseguir, a separação pretendida ainda falhou.

## Solução 04 · JSON e linhas físicas

Em `catalogo.json`, um documento multilinha contém um array com dois produtos. `multiLine => true` permite ler A1 e B2. Contar as quebras de linha mede a formatação do arquivo.

Em `l001/parte_01.jsonl` há sete linhas físicas, seis objetos JSON válidos e uma linha malformada. Entre os seis objetos há uma cópia. A leitura de texto mantém inclusive o erro. Em uma verificação de entrega, mantenha essas contagens separadas.

## Solução 05 · Imutabilidade da entrega

Compare os bytes com o tamanho e o hash por arquivo do manifesto original. A Bronze também compara origem e assinatura do lote com o primeiro selo. O selo do exercício não detecta todas as mudanças físicas, como a inclusão de um arquivo vazio. Só a hora de modificação não prova identidade.

Preserve o original e suspenda o processamento até esclarecer a troca. Restaure a entrega que foi combinada ou peça um lote novo com versão de negócio adequada à correção.

## Solução 06 · COPY INTO e a chave SKU

Com o destino vazio, a primeira cópia adiciona quatro linhas e a segunda adiciona zero. Depois das duas, há quatro linhas e três SKUs distintos. A1 veio com estoques 12 e 14 em arquivos diferentes. Se os dois arquivos já estavam carregados, as duas tentativas podem inserir zero.

Use o nome de arquivo no laboratório 06 para investigar a origem. Falta uma regra da loja para transformar as observações em saldo atual.

## Solução 07 · Schema drift e threshold de rejeição

Mantenha `cupom` no texto bruto e combine com os consumidores quando incorporá-lo à Silver. `sem_valor` viola o contrato numérico. Registre a rejeição em vez de transformá-la em uma venda de valor zero.

- **2 de 10 rejeitadas.** A taxa de 20% atinge o threshold de revisão do item 17.01. Avise a equipe. Se as demais validações passarem, publique as linhas aceitas.
- **10 de 10 rejeitadas.** Bloqueie a publicação. O fluxo do laboratório já trata a rejeição total como falha.
- **0 linhas lidas.** A taxa é indefinida. Suspenda a publicação até conferir o manifesto e confirmar se uma entrega vazia era esperada.

## Solução 08 · Classificar o tipo de conflito

Uma resposta possível seria “Por favor, enviem a correção em um lote novo, com a sequência 3 do pedido 1005 e os campos completos. Vamos preservar o lote anterior e registrar a confirmação junto às duas linhas que ficaram em quarentena.”

Se a correção for aceita e o pedido continuar pago, R$ 56,00 substituem R$ 55,00. O total passa de **R$ 230,00 para R$ 231,00**. Somar R$ 56,00 ao total anterior contaria a venda duas vezes.

Na Silver, o primeiro teste depois da validação procura a versão no histórico e verifica se a imagem mudou. Com R$ 999,00, ela mudou. Com R$ 100,00, o teste seguinte reconhece a versão já aceita e devolve `REPLAY`. O conflito entre linhas do lote só é avaliado depois dessas duas verificações.

O quarto lote é uma hipótese. Mantenha os arquivos dos três lotes originais para que o teste de aceite continue reproduzível.

Com as tabelas da trilha SQL disponíveis, confira também os conflitos. Os dois registros de 1005 têm sequência 2 e conteúdos diferentes. A versão 1 de 1001 já tinha sido aceita por R$ 100,00.

```sql
SELECT lote_id, motivo, id_pedido, sequencia FROM quarentena_pedidos
WHERE motivo LIKE 'CONFLITO%' ORDER BY lote_id, id_pedido, sequencia, arquivo;
```

## Solução 09 · Tombstones

1003 teve a versão 1 aceita e a versão 2 de exclusão. O reenvio da primeira em `l003` é um replay. Já 1008 aparece diretamente com uma exclusão na versão 1. O histórico não comprova uma venda anterior para esse pedido. Os dois permanecem na tabela de estado com `excluido = true`. Nenhum contribui para a Gold.

```sql
SELECT id_pedido, sequencia, operacao, lote_primeiro
FROM silver_eventos WHERE id_pedido IN (1003, 1008)
ORDER BY id_pedido, sequencia;
```

## Solução 10 · Recorte de backfill

A janela inclui os dias 2 e 3. O pedido 1004 está ativo e cancelado em 2 de janeiro. Ele contribui para a contagem de ativos do canal APP, mesmo com receita zero. Uma origem limitada ao dia 3 pode apagar esse grupo e manter o total de receita aparentemente correto.

Na cópia completa, espere zero linhas extras e zero faltantes com `EXCEPT ALL`. Se algo mudou fora da janela, confira a condição de substituição e se a Gold original mudou entre as leituras.

## Solução 11 · Escopos dos parâmetros

Na configuração fornecida, `esquema` vem do target e vira o padrão do job. `lote_id` pode mudar em cada run. A tarefa `contexto` calcula `origem_path`. A Bronze recebe o caminho pelo widget `:origem_path`. A auditoria usa `job-{{job.run_id}}`. Duas execuções independentes do mesmo lote podem ter a mesma pasta e IDs de execução diferentes.

## Solução 12 · DAG no workspace

Monte `contexto → bronze → silver → gold`. A auditoria depende das três tarefas de escrita e usa `ALL_DONE`. Para `l001`, o caminho termina em `/entrada/pedidos/l001/`. Procure o ID do run com o prefixo `job-` na auditoria do bundle.

São oito linhas Bronze, três rejeitadas e cinco versões atribuídas à primeira entrega. Se essa é uma repetição após o terceiro lote, use `fase=l003`. As cinco versões históricas não são cinco inserções novas.

## Solução 13 · Notebook master ou Run Job?

Para a escolha dinâmica, o master pode chamar `dbutils.notebook.run` e validar o pequeno JSON devolvido por `exit`. O filho consulta a Silver e devolve oito classificadas e três rejeitadas em `l001`. No teste com `l999` sem registros, o master deve recusar o retorno vazio de classificações.

Para a cadeia fixa, prefiro o grafo do Jobs, que expõe a primeira falha e permite reparo. Use Run Job para chamar outro fluxo reutilizável. Em ambos os casos os resultados duráveis ficam no Delta.

## Solução 14 · Task value literal

1. Compare a referência com a chave real da tarefa e a saída publicada. Corrija grafia ou nome da chave.
2. Confirme `depends_on` e o run do produtor. Executar o notebook isoladamente não publica um valor para outro job. Corrija a dependência e execute o grafo.
3. Veja o campo de parâmetros da tarefa Bronze. Mova a referência dinâmica para esse campo e use `:origem_path` no SQL. Investigue também um parâmetro do job com o mesmo nome.

Uma referência literal sugere primeiro erro de resolução ou de posição. Dependendo da configuração, uma chave inexistente pode interromper a tarefa antes de qualquer leitura.

## Solução 15 · Streaming incremental

Com a origem isolada e entregas em ordem, a Bronze declarativa acumula 5, 5 e 9 linhas. Na repetição sem novidades, 1001 continua com R$ 100,00. Após `02_mudancas.json`, passa para R$ 120,00 e 1003 sai do estado ativo. A descoberta incremental evita reler o primeiro arquivo. A sequência determina qual atualização prevalece.

## Solução 16 · Snapshots e exclusões implícitas

Congele a aplicação de exclusões. Compare cobertura, região, horário, versão e sinal de fechamento com a entrega anterior. Uma região inteira ausente pode indicar uma extração parcial. Só compare chaves ausentes entre snapshots completos da mesma cobertura. Preserve ambas as entradas.

Com `AUTO CDC FROM SNAPSHOT`, a versão ordena as fotografias. Em SQL, `WITH VERSION` permite escolher a versão seguinte. Uma numeração correta não compensa uma entrega incompleta.

## Solução 17 · ERP e API

No ERP, capturaria uma fotografia inicial e a posição consistente no log. Usaria a chave e a versão para aplicar mudanças, inclusive exclusões. Conferiria mudanças de schema, conectividade e retenção. Se o log expirar, será preciso reconstruir uma base consistente.

Na API, controlaria a taxa de 100 chamadas por minuto, com margem para retries. Guardaria cada página antes de avançar o cursor e encerraria com o sinal de fim da API e um manifesto. Repetições exigem chave e versão. Use credenciais gerenciadas. Se o cursor expirar, retome de um ponto suportado e reconcilie a sobreposição.

## Solução 18 · Incidente de imutabilidade

A cópia de `adicao_proibida.jsonl` muda a assinatura de `l002`. A Bronze deve recusar o conteúdo. Confira que o selo anterior permanece e que Silver e Gold não publicaram nada novo. Verifique a auditoria na execução do job.

Remova apenas a cópia de teste. Depois de conferir a entrega original, repare o run e compare as métricas. Uma correção legítima precisa de outra entrega. Alterar o selo apagaria a evidência da divergência.

## Solução 19 · Retenção e SLA

Os 30 dias de origem protegem a reconstrução exigida. No pipeline fornecido, `pipelines.cdc.tombstoneGCThresholdInSeconds` vale 604800 segundos, sete dias. Para atrasos de cinco dias sobram dois dias de margem. Confirme se bastam para detectar e reparar falhas.

Um consumidor de CDF parado por sete dias ainda precisa de tempo para recuperar o atraso. Se o reparo e a recuperação puderem gastar mais dois dias, planeje uma janela superior a nove dias para os recursos de que depende e teste o pior caso. Confirme log, arquivos, acesso e renovação de credenciais. Com a versão expirada, use uma fotografia consistente e reconcilie o novo ponto de partida.

## Solução 20 · Testar, promover, recuperar

Primeiro suspenda novas escritas e delimite os lotes afetados. Compare o schema gravado e os resultados com a última versão confiável. Teste o código corrigido, valide o bundle e faça um teste curto no ambiente de destino.

Recalcule a faixa a partir das entradas retidas ou avalie uma restauração se o histórico permitir. Considere os efeitos nos consumidores de CDF. Só libere após conferir chaves, tipos, cobertura, receita e replay. Se nem a fonte nem uma versão confiável estiverem disponíveis, registre a lacuna e solicite uma nova extração.

## Solução 21 · Aceite do projeto

O aceite acompanha o estado mais avançado. Após reaplicar `l002`, use `fase=l003`. Continuam 23 linhas Bronze, 7 rejeições, 12 versões e 8 pedidos no estado. Seis seguem ativos. 1002 está estornado na versão 3. 1003 e 1008 permanecem excluídos. A receita é R$ 230,00.

Um novo run pode acrescentar uma linha de auditoria sem alterar vendas. Um evento atrasado ainda desconhecido pode acrescentar uma versão ao histórico sem substituir a versão vigente. Compare também as chaves e os motivos. Só o total não comprova recuperação.

```sql
SELECT COUNT(*) AS fisicos, COUNT_IF(NOT excluido) AS ativos,
       SUM(valor) FILTER (WHERE NOT excluido AND status = 'PAGO') AS receita
FROM silver_pedidos;
```
