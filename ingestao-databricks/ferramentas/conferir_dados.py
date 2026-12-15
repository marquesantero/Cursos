"""Confere o material local e calcula as métricas esperadas sem Databricks."""
import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
import re

DATA = Path(__file__).resolve().parents[1] / 'dados'
GABARITO = {
    'l001': (9, 8, 3, 5, 5, 5, Decimal('195.00')),
    'l002': (8, 16, 6, 9, 6, 5, Decimal('280.00')),
    'l003': (7, 23, 7, 12, 8, 6, Decimal('230.00')),
}


def conferir_manifesto():
    manifesto = json.loads((DATA / 'manifesto.json').read_text(encoding='utf-8'))
    for item in manifesto:
        conteudo = (DATA / item['arquivo']).read_bytes()
        if len(conteudo) != item['bytes'] or hashlib.sha256(conteudo).hexdigest() != item['sha256']:
            raise ValueError(f"Arquivo divergente do manifesto: {item['arquivo']}")
    return len(manifesto)


def converter(linha):
    try:
        evento = json.loads(linha)
    except json.JSONDecodeError:
        return None, 'JSON_INVALIDO'
    if not isinstance(evento, dict):
        return None, 'JSON_SEM_OBJETO'
    pedido, seq = evento.get('id_pedido'), evento.get('sequencia')
    if type(pedido) is not int or pedido < 1 or not str(evento.get('id_evento') or '').strip():
        return None, 'CHAVE_INVALIDA'
    op = evento.get('operacao')
    if type(seq) is not int or seq < 1 or op not in ('I', 'U', 'D'):
        return None, 'CDC_INVALIDO'
    try:
        instante = datetime.fromisoformat(evento['criado_em'])
    except (KeyError, TypeError, ValueError):
        return None, 'TIMESTAMP_INVALIDO'
    status, canal = evento.get('status'), evento.get('canal')
    if status not in ('PAGO', 'PENDENTE', 'CANCELADO', 'ESTORNADO') or canal not in ('APP', 'WEB'):
        return None, 'DOMINIO_INVALIDO'
    raw = str(evento.get('valor') or '')
    try:
        valor = Decimal(raw)
        if not re.fullmatch(r'-?[0-9]+([.][0-9]{1,2})?', raw) or valor < 0:
            raise ValueError('Valor fora do contrato')
    except (InvalidOperation, ValueError):
        return None, 'VALOR_INVALIDO'
    return ((pedido, seq), (op, instante, canal, status, valor)), None


def calcular():
    ledger, atuais = {}, {}
    total_bronze = total_rejeitadas = 0
    for lote, esperado in GABARITO.items():
        brutas = [(f.name, linha) for f in sorted((DATA / 'entrada/pedidos' / lote).glob('*.jsonl'))
                  for linha in f.read_text(encoding='utf-8').splitlines()]
        bronze = sorted(set(brutas))
        total_bronze += len(bronze)
        tipadas = [converter(linha) for _, linha in bronze]
        imagens_por_versao = defaultdict(set)
        for registro, erro in tipadas:
            if not erro:
                chave, imagem = registro
                imagens_por_versao[chave].add(imagem)

        motivos = Counter()
        novos = {}
        for registro, erro in tipadas:
            if erro:
                motivos[erro] += 1
                continue
            chave, imagem = registro
            if chave in ledger:
                motivos['REPLAY' if ledger[chave] == imagem else 'CONFLITO_HISTORICO'] += 1
            elif len(imagens_por_versao[chave]) > 1:
                motivos['CONFLITO_NO_LOTE'] += 1
            else:
                motivos['NOVO'] += 1
                novos[chave] = imagem

        ledger.update(novos)
        for (pedido, seq), imagem in novos.items():
            if pedido not in atuais or seq > atuais[pedido][0]:
                atuais[pedido] = (seq, imagem)
        total_rejeitadas += sum(n for m, n in motivos.items() if m not in ('NOVO', 'REPLAY'))
        ativos = [img for _, img in atuais.values() if img[0] != 'D']
        receita = sum((img[-1] for img in ativos if img[3] == 'PAGO'), Decimal('0.00'))
        medido = len(brutas), total_bronze, total_rejeitadas, len(ledger), len(atuais), len(ativos), receita
        if medido != esperado:
            raise AssertionError(f'{lote}: esperado {esperado}, medido {medido}')
        print(f'{lote}: Bronze acumulada={total_bronze}, quarentena={total_rejeitadas}, '
              f'versões={len(ledger)}, físicos={len(atuais)}, ativos={len(ativos)}, receita={receita}')
        print('  Decisões deste lote:', dict(sorted(motivos.items())))


if __name__ == '__main__':
    print(f'Manifesto íntegro: {conferir_manifesto()} arquivos.')
    calcular()
