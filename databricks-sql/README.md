# Databricks SQL na prática

**Nível avançado.** Voltado a quem já escreve consultas com `SELECT`, `WHERE`, `JOIN`, `GROUP BY` e CTEs e tem noções de funções de janela.

Curso em português com 16 módulos, 25 exercícios comentados e um projeto final. Um comércio eletrônico fictício conecta as consultas analíticas aos laboratórios de Delta Lake, CDC, desempenho e Unity Catalog.

[**Ler o notebook**](Curso_Databricks_SQL.ipynb) · [**Baixar o arquivo .ipynb**](https://raw.githubusercontent.com/marquesantero/Cursos/main/databricks-sql/Curso_Databricks_SQL.ipynb)

## Como praticar

1. Abra o Databricks e importe o arquivo na área **Workspace → Import**. Confirme **SQL** como linguagem do notebook.
2. Conecte o compute e execute o **módulo 0** para criar a base. Mantenha a mesma sessão durante os exercícios.
3. Antes dos laboratórios com tabelas persistentes, configure e confirme o catálogo e o schema exclusivo nas **seções 0.13 a 0.15**.
4. Confira os pré-requisitos dos modelos opcionais antes de copiar seu SQL para uma célula executável.

O percurso executável foi testado na **Databricks Free Edition**. O notebook inclui os resultados esperados e suas interpretações em texto.

[Importação de notebooks no Databricks](https://docs.databricks.com/aws/en/notebooks/notebook-export-import) · [Limitações da Free Edition](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations)

## Consulta rápida

- **2.07** — Diagnosticar uma soma inflada por um join de pedidos com itens.
- **8.06 a 8.10** — Identificar pedidos repetidos em arquivos, reconciliar a receita e tratar registros inválidos.
- **9.14** — Conferir se uma recuperação Delta preservou os dados e a multiplicidade das linhas.
- **10.07 a 10.12** — Testar reexecução, eventos atrasados e uma marca de exclusão em CDC.
- **11.01 a 11.08** — Ler planos e praticar estatísticas, liquid clustering e `OPTIMIZE`.
