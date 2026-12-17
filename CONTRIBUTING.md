# Como contribuir

Você pode contribuir contando onde uma aula ficou difícil de acompanhar, corrigindo um exemplo ou adicionando um curso à coleção. Ao contribuir com um curso existente, indique o módulo ou arquivo que você está tratando.

## Abra uma issue ou envie uma correção

- **Encontrou um problema?** Abra uma [issue de erro](https://github.com/marquesantero/Cursos/issues/new?template=erro-no-curso.yml). Informe o curso, o módulo ou arquivo, o que aconteceu e o que você esperava. Se envolver execução, indique o tipo de compute, a edição do Databricks e a versão do runtime quando disponível.
- **Tem uma ideia?** Use o [formulário de sugestão](https://github.com/marquesantero/Cursos/issues/new?template=sugestao.yml). Explique qual dúvida ou tarefa do aluno ela resolve. Para uma mudança ampla em um curso que já existe, discutir o recorte na issue ajuda a evitar retrabalho.
- **Já tem uma correção pequena?** Pode abrir um pull request diretamente. Se houver uma issue relacionada, inclua o número na descrição.

## Adicione um curso à coleção

Se a ideia ainda estiver tomando forma, use o [formulário de novo curso](https://github.com/marquesantero/Cursos/issues/new?template=novo-curso.yml) para apresentar o tema, a quem se destina e o que o aluno vai conseguir fazer ao final. Se o material já estiver pronto para revisão, você pode enviar um pull request diretamente.

1. **Crie uma pasta para o curso**, com um nome curto em minúsculas, como `analise-de-dados-com-sql/`.
2. **Escreva o README do curso.** Use o [modelo de README](.github/modelos/README-curso.md) ou organize as informações de outro jeito. O aluno precisa encontrar o objetivo, os pré-requisitos, o arquivo inicial e as instruções para estudar e executar os exemplos.
3. **Inclua o material e os arquivos de apoio.** Use o formato que melhor serve ao curso. Se houver dados, notebooks, scripts, exercícios ou gabaritos, mantenha-os na pasta do curso e aponte para eles com links relativos. Indique de onde vieram os materiais de terceiros e a licença ou autorização que permite publicá-los.
4. **Adicione o curso ao [catálogo da coleção](README.md#cursos-disponíveis)** com o nome, uma descrição curta e um link para a pasta. Confira se alguém que acabou de clonar o repositório consegue partir desse link e chegar à primeira aula.
5. **Abra o pull request.** Informe a quem se destina o curso, por onde começar a revisão, o que você testou e se alguma prática exige um ambiente, conta ou permissão específica.

## Envie um pull request

1. Faça um fork e crie uma branch a partir da `main` atual.
2. Edite os arquivos do curso existente ou adicione a pasta do curso novo. Se mover arquivos, atualize os links e os passos de execução que apontam para eles.
3. Confira a mudança. Para textos, confira links e instruções. Para exemplos e exercícios, rode o trecho afetado e compare com a explicação ou o gabarito sempre que tiver o ambiente. No PR, informe o que conseguiu testar e o que depende de outro ambiente.
4. Abra o pull request para `marquesantero/Cursos:main`. Descreva o problema, a mudança e como um revisor pode conferi-la.

## Revise como aluno

- Escreva em português e use os nomes da interface e dos comandos que o aluno vai encontrar. Diga onde executar, quais pré-requisitos são necessários e que saída indica que deu certo.
- Para um comando que dependa de edição, runtime ou permissões, indique essas condições e a documentação oficial que as confirma.
- Use dados sintéticos ou dados que você tenha autorização para compartilhar. Ao reaproveitar material, indique a fonte e a licença no PR.
- Envie notebooks em `.ipynb` com as saídas e a contagem de execução limpas. Para mostrar uma saída útil, inclua um exemplo sintético no texto, com a informação que o aluno deve observar. Revise também os metadados e anexos para remover credenciais, identificadores de workspace e dados pessoais. Arquivos `.dbc` de execução ficam fora do repositório.

A checagem do pull request verifica arquivos `.dbc` e saídas gravadas no formato `.ipynb`. Para repetir a checagem na raiz do clone, execute `python3 .github/scripts/verificar_material.py` após adicionar os arquivos novos com `git add`.

Consulte o [código de conduta](CODE_OF_CONDUCT.md) para participar das conversas e a [política de segurança](SECURITY.md) para comunicar problemas que envolvam dados sensíveis.
