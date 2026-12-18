# Databricks notebook source
# MAGIC %md
# MAGIC # Farol · teste de integração da regra DEMORA
# MAGIC O job falha se a expressão Spark discordar dos exemplos aprovados ou da função local.

# COMMAND ----------

from pyspark.sql import functions as F
from contrato_farol import classificar, ler_contrato

contrato = ler_contrato()
casos = [(None, "REVER_RELOGIO"), (-1, "REVER_RELOGIO"), (899, "OK"),
         (900, "OK"), (901, "AVISAR")]
if (contrato["versao"], contrato["threshold"]) != (1, 900):
    raise ValueError("A definição ainda não foi aprovada para estes testes")

# COMMAND ----------

dados = spark.createDataFrame(
    [(s, esperado, classificar(s, contrato)) for s, esperado in casos],
    "segundos LONG, esperado STRING, local STRING"
)
tempo = F.col("segundos")
resultado = dados.withColumn(
    "observado",
    F.when(tempo.isNull() | (tempo < 0), "REVER_RELOGIO")
     .when(tempo > contrato["threshold"], contrato["acao"])
     .otherwise("OK")
)
falhas = resultado.where(
    ~F.col("observado").eqNullSafe(F.col("esperado"))
    | ~F.col("local").eqNullSafe(F.col("esperado"))
)
if falhas.limit(1).count():
    falhas.orderBy("segundos").show()
    raise ValueError("A regra DEMORA divergiu dos casos de referência")
print(f"OK · regra {contrato['regra']} v{contrato['versao']} · {len(casos)} casos")
