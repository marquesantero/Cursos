# Contrato como código · laboratório opcional de 11.09

Operações pediu para avisar quando a entrega levar mais de 15 minutos. Uma pessoa implementou `> 900` e outra usou `>= 900`. Qual exemplo consegue distinguir as duas versões?

Comece com três tentativas, aos 899, 900 e 901 segundos. Anote o resultado de cada expressão antes de abrir o gabarito. Você pode concluir a parte local com Python e um terminal.

| Arquivo | O que conferir |
| --- | --- |
| [contrato.json](contrato.json) | Unidade, threshold, ação, responsável e versão aprovados |
| [contrato_farol.py](contrato_farol.py) | Validação da configuração e classificação de cada tentativa |
| [test_contrato.py](test_contrato.py) | Exemplos com respostas fixas, independentes da implementação |
| [validar_demora.py](validar_demora.py) | Comparação da função local com a expressão Spark |
| [databricks.yml](databricks.yml) | Job de integração opcional em ambiente de desenvolvimento |

O formato de [contrato.json](contrato.json) é específico deste laboratório. Se sua organização adotar o [Open Data Contract Standard](https://github.com/bitol-io/open-data-contract-standard), valide o documento contra a versão do padrão adotada e faça a tradução explícita para os testes do consumidor.

## 1 · Teste no computador

Entre nesta pasta com Python 3.10 ou posterior. Os testes locais usam apenas a biblioteca padrão.

```bash
python -m unittest -v
```

Espere **cinco testes aprovados**. A entrega de 900 segundos ainda passa. Somente a de 901 gera `AVISAR`. Se a duração estiver ausente ou negativa, a ação será `REVER_RELOGIO`. O teste de fronteira separa uma mudança de operador de uma simples troca de threshold.

**Por que o teste pode falhar mesmo com código válido?** Compare o arquivo de configuração com os exemplos fixos de [test_contrato.py](test_contrato.py). Se tanto a regra quanto as respostas esperadas fossem calculadas a partir do mesmo threshold, uma mudança acidental poderia passar despercebida.

### Mude uma coisa por vez

1. Faça uma cópia da **pasta inteira** e abra o terminal nessa cópia. O programa procura o JSON ao lado do código.
2. Em `contrato.json`, altere apenas `threshold` de 900 para 600. Rode `python -m unittest -v` de novo.
3. Procure três falhas. Uma aponta a divergência da versão aprovada. As outras duas são os casos de 899 e 900 segundos. Explique por que 901 continua passando no teste, mesmo com a mudança.
4. Volte a 900 e rode a suíte. Depois, apenas na cópia, troque `>` por `>=` na comparação de `classificar`. Qual caso falhou desta vez? Restaure a comparação original e confirme os cinco testes verdes antes de seguir.

**Conferência** · A tentativa de 901 segundos já gerava aviso nas duas configurações. A troca isolada de operador afeta a igualdade em 900 segundos. Para medir o efeito sobre a fila da Farol, volte ao [notebook SQL](../Curso_Qualidade_de_Dados_Databricks.ipynb) e tente o exercício 24.

Para uma mudança de política real, peça a Operações que aprove os casos de 599, 600 e 601 segundos, documente o efeito sobre o alerta de 900 e revise a versão e os testes local e Spark juntos.

Na prática, um tempo inválido vai para análise de relógio antes de avaliar o atraso. Esse caminho equivale à proteção do envelope em 3.02 do curso principal. O laboratório usa segundos inteiros para isolar a fronteira da regra.

## 2 · Teste com Spark no Databricks

Use um workspace de desenvolvimento com acesso a Jobs, arquivos do workspace e compute serverless para notebooks Python. O [bundle](databricks.yml) cria um job sem agenda. O [notebook de integração](validar_demora.py) compara a função Python, uma expressão Spark e os resultados aprovados para cinco casos sintéticos. Ele não altera as tabelas do curso.

Com a [CLI do Databricks](https://docs.databricks.com/aws/en/dev-tools/cli/bundle-commands) autenticada no workspace de estudo, execute os comandos nesta pasta. Confira a identidade, o destino e as permissões antes de implantar. A execução pode consumir recursos.

```bash
databricks current-user me
databricks bundle validate -t dev
databricks bundle deploy -t dev
databricks bundle run -t dev conferir_demora
```

A validação confere a configuração do projeto. A execução do job testa os dados. Em caso de erro, consulte a tarefa `validar_casos`. Quando terminar, revise o destino e os recursos listados por `databricks bundle destroy -t dev` antes de confirmar a remoção do laboratório.

## 3 · Leve a verificação para a integração contínua

Em uma revisão de código, rode os testes locais antes do deploy. Em um runner Linux já configurado com Python, use como etapa do seu fluxo de CI o bloco abaixo, a partir desta pasta.

```bash
set -euo pipefail
python -m unittest -v
```

Em um ambiente de integração autorizado e isolado, execute os comandos de validação, implantação e teste da etapa 2, falhando o fluxo se qualquer comando retornar erro. Não exponha credenciais a código de contribuições externas. Só permita promoção depois da aprovação dos testes e de quem responde pelo contrato. Consulte [CI/CD no Databricks](https://docs.databricks.com/aws/en/dev-tools/ci-cd).

O exercício não configura um runner nem cria uma automação em um repositório remoto.

**Ao terminar**, guarde o caso de fronteira, o resultado esperado e o observado. Cinco testes aprovados mostram que os casos conhecidos foram respeitados. Para decidir se o limite de 15 minutos continua adequado, use dados de operação e o backtest do módulo 10.
