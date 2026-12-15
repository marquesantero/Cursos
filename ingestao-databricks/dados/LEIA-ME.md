# Dados fictícios e contrato de publicação

Envie `entrada/` para a raiz do volume `landing`. Preserve a hierarquia `entrada/pedidos/l001` e assim por diante. Carregue todos os arquivos de um lote antes de disparar o job. O manifesto verifica a cópia local. Em produção, o publicador publica o manifesto de entrega somente quando todas as partes estiverem disponíveis.

- `entrada/` contém a origem principal. Há um JSON malformado, chaves ausentes, valores inválidos, reenvios, exclusões e duas imagens diferentes na mesma versão.
- `formatos/` contém arquivos para os laboratórios de leitura. Cada subpasta guarda um formato por vez. O laboratório de `COPY INTO` usa apenas `formatos/csv/`.
- `pipeline/` alimenta a trilha Lakeflow e usa arquivos separados. O produtor garante uma imagem por chave e sequência. A quarta parte traz um valor negativo para testar a regra de qualidade.
- `incidentes/` oferece um arquivo para a simulação de quebra de imutabilidade. Use uma cópia da origem em outro schema/volume para esse teste.

As datas e os valores foram escolhidos para que os gabaritos sejam reproduzíveis. Os arquivos binários são dados reais nos respectivos formatos.
