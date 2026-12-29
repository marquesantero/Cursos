# Quais arquivos devo enviar?

Para a primeira carga, abra o volume `landing` do schema que você preparou. Envie as duas partes de `l001` e confira o caminho de uma delas. No percurso SQL pela interface, o exemplo fica assim.

```text
/Volumes/workspace/curso_ingestao_ui/landing/entrada/pedidos/l001/parte_01.jsonl
```

Se o seu catálogo ou schema for outro, ajuste essas duas partes do caminho. Se aparecer `landing/dados/entrada/`, há uma pasta a mais. Dentro de `landing`, a pasta da origem principal se chama `entrada`.

## Antes de iniciar o job

1. Abra o [manifesto](manifesto.json) e procure os arquivos do lote. Compare os nomes e tamanhos com o que está no volume. O [script de conferência](../ferramentas/conferir_dados.py) verifica os arquivos **locais**.
2. Confira se o envio terminou. Nos arquivos `.jsonl`, cada linha é uma tentativa de enviar um objeto JSON. Preserve inclusive as linhas com erro. A turma vai investigar o destino delas na Silver.
3. Deixe cada lote em sua própria pasta. Você pode enviar os três de uma vez. Processe `l001`, confira o resultado e só então avance para `l002` e `l003`.

## As outras pastas

- `formatos/` reúne amostras para os [laboratórios 06 e 07](../documentacao/01_workspace.md#5-praticar-com-formatos-e-copy-into). A prática de `COPY INTO` usa só `formatos/csv/`.
- `pipeline/` alimenta a prática declarativa do Lakeflow. Essa origem garante uma imagem por chave e sequência. Envie as partes conforme o roteiro para conseguir identificar a atualização que recebeu um valor negativo.
- `incidentes/` contém uma venda para o [teste de alteração de lote](../documentacao/03_operacao.md#prática-de-plantão--o-arquivo-chegou-depois-do-fechamento). Use somente em uma cópia de treino, depois de registrar o selo.
- O [Auto Loader em PySpark](../documentacao/04_pyspark.md#5-auto-loader-com-checkpoint) usa as duas partes de `l001` em outra pasta. Nesse teste, você vai enviá-las uma de cada vez.

Os pedidos e as situações são fictícios. Os arquivos Parquet, ORC e Avro estão gravados nos respectivos formatos. Volte ao [roteiro do curso](../COMECE_AQUI.md) para escolher a próxima prática.
