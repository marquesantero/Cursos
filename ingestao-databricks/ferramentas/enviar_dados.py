"""Publica arquivos didáticos em um volume já preparado, preservando paths."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile


def digerir(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', required=True)
    parser.add_argument('--catalogo', default='workspace')
    parser.add_argument('--esquema', required=True)
    parser.add_argument('--grupo', choices=('entrada', 'formatos', 'pipeline'), required=True)
    args = parser.parse_args()
    if not re.fullmatch(r'[a-z][a-z0-9_]*', args.catalogo) or not re.fullmatch(r'curso_ingestao(?:_[a-z0-9_]+)?', args.esquema):
        parser.error('Use um catálogo nomeado e um schema dedicado curso_ingestao[_sufixo].')
    root = Path(__file__).resolve().parents[1] / 'dados'
    manifesto = json.loads((root / 'manifesto.json').read_text(encoding='utf-8'))
    arquivos = [item for item in manifesto if item['arquivo'].startswith(args.grupo + '/')]
    for item in arquivos:
        local = root / item['arquivo']
        if digerir(local) != item['sha256']:
            raise SystemExit(f"Arquivo local diverge do manifesto: {item['arquivo']}")

    prefixo = f'dbfs:/Volumes/{args.catalogo}/{args.esquema}/landing/'
    pastas = sorted({str(Path(item['arquivo']).parent) for item in arquivos})
    for pasta in pastas:
        subprocess.run(['databricks', 'fs', 'mkdir', prefixo + pasta, '--profile', args.profile], check=True)

    with tempfile.TemporaryDirectory(prefix='curso-ingestao-') as tmp:
        for item in arquivos:
            remoto = prefixo + item['arquivo']
            local = root / item['arquivo']
            upload = subprocess.run(['databricks', 'fs', 'cp', str(local), remoto, '--profile', args.profile],
                                    text=True, capture_output=True)
            if upload.returncode:
                copia = Path(tmp) / 'amostra'
                download = subprocess.run(['databricks', 'fs', 'cp', remoto, str(copia), '--profile', args.profile],
                                          text=True, capture_output=True)
                if download.returncode or not copia.exists():
                    raise SystemExit(f'Falha ao enviar {remoto}: {upload.stderr.strip()}')
                if digerir(copia) != item['sha256']:
                    raise SystemExit(f'O arquivo remoto tem outro conteúdo. Preserve o original: {remoto}')
                copia.unlink()
                print(f'Já publicado, hash conferido: {item["arquivo"]}')
            else:
                print(f'Enviado: {item["arquivo"]}')


if __name__ == '__main__':
    main()
