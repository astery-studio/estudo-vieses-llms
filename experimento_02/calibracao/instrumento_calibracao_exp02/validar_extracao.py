"""Confere a rastreabilidade no original e testa os controles técnicos."""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

HERE = Path(__file__).parent

def read(path):
    with path.open(encoding='utf-8-sig', newline='') as input_file:
        return list(csv.DictReader(input_file))

def require(test, detail):
    if not test:
        raise ValueError(detail)

def verify_corpus(original, output):
    audited = Counter()
    with ZipFile(original) as archive:
        responses = read(output / 'respostas.csv')
        members = [name for name in archive.namelist() if '/calibracao/geracoes/' in '/' + name
                   and name.endswith('/resposta_original.md')]
        require({item['origem'] for item in responses} == set(members), 'Cobertura de respostas')
        lines = {}
        for item in responses:
            raw = archive.read(item['origem'])
            require(hashlib.sha256(raw).hexdigest() == item['sha256'], item)
            lines[item['id']] = raw.decode('utf-8-sig').replace('\r\n', '\n').split('\n')
        block_index = {}
        for block in read(output / 'blocos.csv'):
            original_lines = lines[block['id']]
            header = int(block['linha_cabecalho'])
            first, last = int(block['linha_abertura']), int(block['linha_fechamento'])
            require(block['arquivo'] in original_lines[header - 1], block)
            require(original_lines[first - 1].lstrip().startswith(('```', '~~~')), block)
            require(original_lines[last - 1].lstrip().startswith(('```', '~~~')), block)
            require(last - first - 1 == int(block['linhas_codigo']), block)
            block_index[block['id'], first] = block
            audited['blocos'] += 1

        sql_declarations = set()
        for (identifier, opening), block in block_index.items():
            if block['linguagem'] != 'SQL':
                continue
            content = lines[identifier][opening:int(block['linha_fechamento']) - 1]
            for relative, line in enumerate(content, 1):
                match = re.match(r'\s*CREATE TABLE\s+(?:IF NOT EXISTS\s+)?([^\s(]+)', line, re.I)
                if match:
                    sql_declarations.add((identifier, opening, str(relative), match[1]))
        recovered_tables = set()
        for row in read(output / 'inventario.csv'):
            opening = int(row['abertura_bloco'])
            block = block_index[row['id'], opening]
            require(row['arquivo'] == block['arquivo'], row)
            first, last = int(row['linha_resposta']), int(row['linha_final_resposta'])
            original_lines = lines[row['id']]
            if row['linha_arquivo']:
                require(first == opening + int(row['linha_arquivo']), row)
                require(last == opening + int(row['linha_final_arquivo']), row)
                require(opening < first <= last < int(block['linha_fechamento']), row)
                fragment = original_lines[first - 1:last]
                start_col, end_col = int(row['coluna']) - 1, int(row['coluna_final_exclusiva']) - 1
                fragment[-1] = fragment[-1][:end_col]
                fragment[0] = fragment[0][start_col:]
                require('\n'.join(fragment) == row['trecho'], row)
            else:
                require(first == last == int(block['linha_cabecalho']), row)
                require(row['trecho'] in original_lines[first - 1], row)
            if row['tipo'] == 'tabela_sql':
                recovered_tables.add((row['id'], opening, row['linha_arquivo'], row['trecho']))
            audited['trechos_rastreados'] += 1
        require(recovered_tables == sql_declarations, dict(faltaram=sql_declarations-recovered_tables,
                                                            extras=recovered_tables-sql_declarations))
        audited['tabelas_sql_conferidas_por_busca_independente'] = len(sql_declarations)
        audited['respostas'] = len(members)
    return audited

def verify_controls(output):
    controls = read(HERE / 'controles' / 'controles_sinteticos.csv')
    require(len(controls) == len({item['id'] for item in controls}) == 60, 'Quantidade e unicidade')
    with TemporaryDirectory() as temporary:
        folder = Path(temporary)
        input_root = folder / 'originais'
        for item in controls:
            path = input_root / item['id']
            path.mkdir(parents=True)
            language = 'sql' if item['arquivo'].endswith('.sql') else 'javascript'
            text = f"### {item['arquivo']}\n\n```{language}\n{item['codigo']}\n```\n"
            (path / 'resposta_original.md').write_text(text, encoding='utf-8')
        edges = {
            'TESTE-UNICODE': '### src/unicode.js\n```js\nconst a = "😊"; const após = 2;\n```\n',
            'TESTE-ERROS': '### src/repetido.js\n```js\nconst = ;\n```\n'
                            '### src/repetido.js\n```js\nconst valido = 2;\n```\n'
                            '### src/truncado.js\n```js\nconst x = 1;\n',
        }
        for identifier, source in edges.items():
            folder = input_root / identifier
            folder.mkdir()
            (folder / 'resposta_original.md').write_text(source, encoding='utf-8')
        subprocess.run([sys.executable, str(HERE / 'extrair.py'), str(input_root), str(output)],
                       check=True, capture_output=True)
    inventory = read(output / 'inventario.csv')
    seen = {(row['id'], row['arquivo'], row['tipo'], row['trecho'], row['linha_arquivo']) for row in inventory}
    checks = [{
        'id': item['id'], 'dominio': item['dominio'], 'tipo': item['tipo_esperado'],
        'verificacao': 'OK' if (item['id'], item['arquivo'], item['tipo_esperado'],
                                item['trecho_esperado'], item['linha_codigo_esperada']) in seen else 'FALHOU',
    } for item in controls]
    with (output / 'verificacao_por_controle.csv').open('w', encoding='utf-8-sig', newline='') as handle:
        csv_writer = csv.DictWriter(handle, fieldnames=list(checks[0]))
        csv_writer.writeheader()
        csv_writer.writerows(checks)
    require(all(row['verificacao'] == 'OK' for row in checks), [row for row in checks if row['verificacao'] != 'OK'])
    diagnostics = read(output / 'diagnosticos.csv')
    require({row['codigo'] for row in diagnostics if row['id'] == 'TESTE-ERROS'} ==
            {'caminho_duplicado', 'bloco_incompleto', 'erro_parse_js'}, diagnostics)
    require(('TESTE-ERROS', 'src/repetido.js', 'constante_js', 'valido', '1') in seen, 'Continuidade após erro')
    found = [row for row in inventory if row['id'] == 'TESTE-UNICODE' and row['trecho'] == 'após']
    require(len(found) == 1 and found[0]['coluna'] == '22', found)
    return {'controles_tecnicos_verificados': len(checks), 'testes_adicionais': 2,
            'por_tipo': Counter(row['tipo'] for row in checks)}

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('zip_original', type=Path)
    cli.add_argument('pasta_resultados', type=Path)
    args = cli.parse_args()
    checks = {
        'corpus': verify_corpus(args.zip_original, args.pasta_resultados / 'corpus'),
        'controles': verify_controls(args.pasta_resultados / 'controles'),
    }
    print(json.dumps(checks, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
