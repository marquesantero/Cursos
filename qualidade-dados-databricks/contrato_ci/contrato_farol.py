"""Regra de demora do laboratório. O contrato usa um formato local."""
import json
from pathlib import Path


def validar(config):
    campos = {"regra", "versao", "unidade", "threshold", "acao", "responsavel"}
    if not isinstance(config, dict) or set(config) != campos:
        raise ValueError("Confira os campos obrigatórios e as chaves extras")
    for campo in ("threshold", "versao"):
        if type(config[campo]) is not int or config[campo] <= 0:
            raise ValueError(f"{campo} deve ser um inteiro positivo")
    if (config["regra"], config["unidade"], config["acao"]) != (
        "DEMORA", "segundos", "AVISAR"
    ):
        raise ValueError("Regra, unidade ou ação incompatível com este consumidor")
    dono = config["responsavel"]
    if not isinstance(dono, str) or not dono.strip():
        raise ValueError("A regra precisa de responsável")
    return config


def ler_contrato():
    arquivo = Path(__file__).with_name("contrato.json")
    return validar(json.loads(arquivo.read_text(encoding="utf-8")))


def classificar(segundos, config):
    if segundos is None or segundos < 0:
        return "REVER_RELOGIO"
    return config["acao"] if segundos > config["threshold"] else "OK"
