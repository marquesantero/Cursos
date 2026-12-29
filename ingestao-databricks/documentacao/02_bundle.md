# Frente 2 | Declarative Automation Bundles

Você já sabe executar a ingestão pela interface. Agora imagine que outra pessoa precisa reproduzi-la em um segundo ambiente. O que está salvo nos arquivos do projeto e o que ainda precisa ser preparado no destino?

Abra o terminal na pasta que contém `databricks.yml`. Se estiver no VS Code, abra essa pasta e use **Terminal → New Terminal**. Trabalhe com o mesmo perfil e o mesmo target durante toda a prática. Anote o destino no [caderno de execução](../exercicios/Caderno_de_execucao.md).

Para executar a Bronze e a Silver com DataFrames, siga o roteiro complementar de [ingestão com PySpark e SQL](04_pyspark.md).

## 1. Entender o projeto

Você também encontrará a sigla **DAB** em materiais que usam o nome anterior, Databricks Asset Bundles. O bundle sincroniza o código e descreve recursos. O estado operacional segue no volume, em tabelas Delta e no checkpoint do pipeline. Carregue os dados explicitamente depois da preparação. O bundle exclui `dados/`, o notebook teórico e a documentação da sincronização.

- `databricks.yml` define o projeto e os targets `dev` e `homolog`.
- `recursos/jobs.yml` declara o preparo, a ingestão e o job master.
- `recursos/pipeline.yml` define o pipeline declarativo em modo triggered.
- `laboratorios/` contém os mesmos notebooks usados na interface. Os caminhos das tarefas são relativos ao YAML que os declara.
- `pipelines/pedidos.sql` é a fonte do pipeline e deve ser editada como código SQL do pipeline.

**Escolha uma identidade e um namespace.** O curso assume um catálogo `workspace` existente. O target `dev` usa `curso_ingestao_dev`, e `homolog` usa `curso_ingestao_homolog`. Homologação aqui é outro laboratório. Para ambientes reais, configure `workspace.host`, o workspace/catálogo correto, `permissions`, uma identidade de execução aprovada e `mode: production` conforme a governança. Não compartilhe o mesmo schema entre execuções em paralelo ou entre o job manual e o bundle.

[Visão geral de bundles](https://docs.databricks.com/aws/en/dev-tools/bundles) · [Referência da configuração](https://docs.databricks.com/aws/en/dev-tools/bundles/reference).

## 2. Autenticar e validar

Use a CLI Databricks atual. No terminal, entre na pasta onde está `databricks.yml`. Troque o host de exemplo pelo endereço do workspace. O login OAuth U2M passa pelo navegador. Se sua conta não oferecer autenticação adequada para CLI ou deploy, a frente do workspace usa os mesmos notebooks.

```bash
databricks -v
databricks auth login --host https://SEU-WORKSPACE.cloud.databricks.com --profile curso
databricks current-user me --profile curso
databricks bundle validate -t dev --profile curso
databricks bundle summary -t dev --profile curso
```

**Pare antes do deploy.** Confira o host, a identidade e o target. A configuração inclui o pipeline opcional da seção 5. Se você não puder criar esses recursos, siga pela interface. Quando confirmar o destino, execute apenas o comando de publicação.

```bash
databricks bundle deploy -t dev --profile curso
```

A validação do YAML ainda deixa duas perguntas em aberto. A identidade de execução consegue ler o volume? O compute escolhido aceita o SQL dos notebooks? As próximas etapas testam as duas. Os jobs não têm agenda automática e o pipeline é disparado manualmente.

## 3. Preparar e carregar arquivos

```bash
databricks bundle run -t dev --profile curso preparar_ingestao
python3 ferramentas/enviar_dados.py --profile curso --catalogo workspace --esquema curso_ingestao_dev --grupo entrada
```

O script usa `databricks fs mkdir` e `databricks fs cp` em caminhos `dbfs:/Volumes/...` e compara os bytes remotos quando o upload falha por arquivo já existente. Ele recusa diferenças e preserva arquivos já publicados. Consulte o Catalog Explorer após a primeira carga. O `path` que os notebooks leem usa `/Volumes/...`, sem `dbfs:`.

## 4. Conferir uma execução de cada vez

Execute **uma linha por vez**. Depois de cada comando, espere o job terminar e rode o aceite descrito abaixo. O último comando usa o job master. Onde você procuraria o log da Silver nessa execução?

```bash
databricks bundle run -t dev --profile curso --params lote_id=l001 ingestao_pedidos
databricks bundle run -t dev --profile curso --params lote_id=l002 ingestao_pedidos
databricks bundle run -t dev --profile curso --params lote_id=l003 master_ingestao
```

Após cada run SQL, abra [50_aceite_e_operacao](../laboratorios/50_aceite_e_operacao.ipynb) no Workspace e informe o catálogo do target, `esquema=curso_ingestao_dev` e a fase recém-aplicada. Se usar outro target, use o schema desse target. Anote o total antes de consultar os [indicadores do exemplo](03_operacao.md#indicadores-do-exemplo). Se algo divergir, investigue antes de iniciar o próximo lote.

Para testar a repetição, rode de novo a linha de `l002` depois de `l003`. Mantenha `fase=l003` no aceite e compare as versões dos pedidos 1002 e 1003 com o resultado anterior.

Os defaults do job vêm de `${var.catalogo}` e `${var.esquema}` no deploy. `--params lote_id=...` vale para o run. A tarefa `bronze` recebe `{{tasks.contexto.values.origem_path}}`, avaliado no Jobs. No notebook, o SQL lê `:origem_path`. Se precisar mudar o catálogo por target, defina a variável do bundle e mantenha os mesmos valores em `validate`, `deploy`, `run` e no envio dos dados. Para uma variante configurada na CLI, use `--var catalogo=seu_catalogo`.

[Comandos de bundle](https://docs.databricks.com/aws/en/dev-tools/cli/bundle-commands) · [Parâmetros em bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/job-parameters) · [Comandos de arquivos](https://docs.databricks.com/aws/en/dev-tools/cli/reference/fs-commands).

### Laboratórios complementares no schema do bundle

Se for rodar os laboratórios de formatos, use o mesmo schema no upload e nos notebooks:

```bash
python3 ferramentas/enviar_dados.py --profile curso --catalogo workspace --esquema curso_ingestao_dev --grupo formatos
```

Abra [06_ler_formatos](../laboratorios/06_ler_formatos.ipynb) com `raiz=/Volumes/workspace/curso_ingestao_dev/landing/formatos/`. Em [07_copy_into](../laboratorios/07_copy_into.ipynb), informe `catalogo=workspace` e `esquema=curso_ingestao_dev`. Depois da Gold, use esses mesmos parâmetros em [90_backfill_e_governanca](../laboratorios/90_backfill_e_governanca.ipynb) para testar o reprocessamento.

## 5. Rodar o pipeline declarativo opcional

O pipeline usa Unity Catalog e serverless na edição `ADVANCED` de Lakeflow, com AUTO CDC e expectations. A documentação da Free Edition prevê uma cota de um pipeline ativo por tipo. Confira a região, a cota e as permissões da sua conta antes de executar esta prática opcional. [Requisitos de pipelines serverless](https://docs.databricks.com/aws/en/ldp/serverless) · [Limites da Free Edition](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations).

```bash
python3 ferramentas/enviar_dados.py --profile curso --catalogo workspace --esquema curso_ingestao_dev --grupo pipeline
databricks bundle run -t dev --profile curso pipeline_pedidos
```

O comando anterior carrega os quatro arquivos antes da atualização. Para estudar microincrementos, carregue um arquivo de cada vez pelo Catalog Explorer e execute o pipeline entre uploads. A configuração `curso.pedidos_path` é fixa por target e usa a interpolação de configuração do Spark no código SQL do pipeline. Databricks também oferece parâmetros SQL nomeados configuráveis por atualização. Neste exemplo, mantenha o caminho e o checkpoint associados à mesma fonte. [Parâmetros de pipelines](https://docs.databricks.com/aws/en/ldp/parameters?language=SQL).

## 6. Promover mudanças com controle

1. Em uma branch, altere somente o SQL e a configuração do recurso que precisa mudar. Revise a compatibilidade de colunas no downstream.
2. Rode verificações locais, `bundle validate`, e faça o teste em dev com os três lotes e uma reaplicação. Verifique Runtime, tarefas e saídas de aceite.
3. Deploy em `homolog` com outro schema após provisionamento. Rode a aceitação e compare decisões e totais. Na Free Edition, o pipeline implantado em outro target pode disputar a cota de pipelines ativos com dev. Se necessário, faça a promoção dos jobs e dos notebooks, e teste a prática declarativa em um target por vez.
4. Em produção, execute o deploy por identidade de CI autorizada. Prefira OAuth M2M ou federação de identidade conforme o ambiente. Proteja o pipeline de deploy e a revisão das mudanças. Separe o deploy da execução de um backfill.
5. Para reverter código, faça deploy do commit anterior depois de avaliar compatibilidade com dados já escritos. Reverter código não reverte automaticamente tabelas, checkpoints ou efeitos externos. `bundle destroy` remove recursos gerenciados pelo bundle no target. Tabelas e volumes criados pelo notebook de preparação devem ter limpeza avaliada à parte. Abra o resumo antes de operar recursos persistentes.

[CI/CD com bundles](https://docs.databricks.com/aws/en/dev-tools/ci-cd) · [Modos de deploy](https://docs.databricks.com/aws/en/dev-tools/bundles/deployment-modes) · [Limites Free Edition](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations).
