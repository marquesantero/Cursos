"""Casos fixos aprovados para a regra v1. Execute com python -m unittest -v."""
import unittest

from contrato_farol import classificar, ler_contrato, validar


class ContratoFarol(unittest.TestCase):
    def setUp(self):
        self.config = ler_contrato()

    def test_versao_aprovada(self):
        self.assertEqual((self.config["versao"], self.config["threshold"]), (1, 900))

    def test_fronteira(self):
        casos = [(899, "OK"), (900, "OK"), (901, "AVISAR")]
        for segundos, esperado in casos:
            with self.subTest(segundos=segundos):
                self.assertEqual(classificar(segundos, self.config), esperado)

    def test_sem_tempo_valido(self):
        for segundos in (None, -1):
            self.assertEqual(classificar(segundos, self.config), "REVER_RELOGIO")

    def test_configuracoes_invalidas(self):
        for mudanca in ({"threshold": 0}, {"threshold": True}, {"versao": 0},
                        {"unidade": "minutos"}, {"acao": "BLOQUEAR"},
                        {"responsavel": " "}, {"thresholdd": 1}):
            with self.subTest(mudanca=mudanca), self.assertRaises(ValueError):
                validar({**self.config, **mudanca})

    def test_sem_responsavel(self):
        del self.config["responsavel"]
        with self.assertRaises(ValueError):
            validar(self.config)
