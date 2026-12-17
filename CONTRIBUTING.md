# Como contribuir

Você pode contribuir contando onde uma aula ficou difícil de acompanhar, corrigindo um exemplo, atualizando um link ou propondo um laboratório. O repositório reúne vários cursos. Em cada contribuição, diga qual curso e qual parte você está tratando.

## Abra uma issue ou envie uma correção

- **Encontrou um problema?** Abra uma [issue de erro](https://github.com/marquesantero/Cursos/issues/new?template=erro-no-curso.yml). Informe o curso, o módulo ou arquivo, o que aconteceu e o que você esperava. Se envolver execução, indique o tipo de compute, a edição do Databricks e a versão do runtime quando disponível.
- **Tem uma ideia?** Use o [formulário de sugestão](https://github.com/marquesantero/Cursos/issues/new?template=sugestao.yml). Explique qual dúvida ou tarefa do aluno ela resolve. Para um curso novo ou uma mudança ampla, discutir o recorte na issue ajuda a evitar retrabalho.
- **Já tem uma correção pequena?** Pode abrir um pull request diretamente. Se houver uma issue relacionada, inclua o número na descrição.

## Envie um pull request

1. Faça um fork e crie uma branch a partir da `main` atual.
2. Edite os arquivos do curso correspondente. Se mover arquivos, atualize os links e os passos de execução que apontam para eles.
3. Confira a mudança. Para textos, confira links e instruções. Para exemplos e exercícios, rode o trecho afetado e compare com a explicação ou o gabarito sempre que tiver o ambiente. No PR, informe o que conseguiu testar e o que depende de outro ambiente.
4. Abra o pull request para `marquesantero/Cursos:main`. Descreva o problema, a mudança e como um revisor pode conferi-la.

## Revise como aluno

- Escreva em português e use os nomes da interface e dos comandos que o aluno vai encontrar. Diga onde executar, quais pré-requisitos são necessários e que saída indica que deu certo.
- Para um comando que dependa de edição, runtime ou permissões, indique essas condições e a documentação oficial que as confirma.
- Ao adicionar um curso, use uma pasta própria, inclua um README com pré-requisitos e ponto de partida e adicione o curso ao índice do repositório.
- Use dados sintéticos ou dados que você tenha autorização para compartilhar. Ao reaproveitar material, indique a fonte e a licença no PR.
- Envie notebooks em `.ipynb` com as saídas e a contagem de execução limpas. Para mostrar uma saída útil, inclua um exemplo sintético no texto, com a informação que o aluno deve observar. Revise também os metadados e anexos para remover credenciais, identificadores de workspace e dados pessoais. Arquivos `.dbc` de execução ficam fora do repositório.

A checagem do pull request verifica arquivos `.dbc` e saídas gravadas no formato `.ipynb`. Para repetir a checagem na raiz do clone, execute `python3 .github/scripts/verificar_material.py` após adicionar os arquivos novos com `git add`.

Consulte o [código de conduta](CODE_OF_CONDUCT.md) para participar das conversas e a [política de segurança](SECURITY.md) para comunicar problemas que envolvam dados sensíveis.
