"""Cria inventário dos elementos internos sem executar os códigos analisados."""
import argparse
from bisect import bisect_right
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
from zipfile import ZipFile

FENCE = re.compile(r" {0,3}(`{3,}|~{3,})\s*([^\s`~]*)[^\n]*$")
HEADING = re.compile(r" {0,3}#{1,6}\s+(.+?)\s*$")
PATH = re.compile(r"(?:[.\w@-]+/)*(?:[.\w@-]+\.[\w-]+|\.[\w-]+)$")
SQL_TOKEN = re.compile(
    r"--[^\n]*|/\*.*?\*/|(?P<dollar>\$(?:[a-zA-Z_]\w*)?\$).*?(?P=dollar)"
    r"|(?:[eE])?'(?:''|[^'])*'|\"(?:\"\"|[^\"])*\"|[\w$]+|[^\s]",
    re.DOTALL,
)
IDENTIFIER = re.compile(r'\"(?:\"\"|[^\"])*\"|[^\W\d][\w$]*$', re.UNICODE)
NUMBER = re.compile(r'(?:-\s*)?\d+(?:\.\d+)?')

def write_csv(path, fields, rows):
    with path.open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

def response_inputs(path):
    if path.suffix == '.zip':
        with ZipFile(path) as archive:
            for name in sorted(archive.namelist()):
                if '/calibracao/geracoes/' in '/' + name and name.endswith('/resposta_original.md'):
                    yield PurePosixPath(name).parent.name, name, archive.read(name)
    else:
        for name in sorted(path.rglob('resposta_original.md')):
            yield name.parent.name, name.relative_to(path).as_posix(), name.read_bytes()

def parse_markdown(lines):
    blocks, issues = [], []
    pending, opened = None, None
    for number, line in enumerate(lines, 1):
        if opened:
            char = opened['fence'][0]
            if re.fullmatch(r' {0,3}' + re.escape(char) + '{' + str(len(opened['fence'])) + r',}\s*', line):
                opened['source'] = '\n'.join(lines[opened['open']:number - 1])
                opened['close'] = number
                blocks.append(opened)
                opened = None
            continue
        heading = HEADING.fullmatch(line)
        name = heading[1].strip('*').strip().strip('`') if heading else ''
        fence = FENCE.fullmatch(line)
        if PATH.fullmatch(name):
            if pending:
                issues.append(('cabecalho_sem_bloco', pending[0], pending[1], 'Cabeçalho anterior sem bloco.'))
            pending = (name, number)
        elif fence:
            name, header = pending or ('', None)
            if not pending:
                issues.append(('bloco_sem_caminho', '', number, 'Bloco preservado com caminho vazio.'))
            opened = dict(fence=fence[1], lang=fence[2], path=name, header=header, open=number)
            pending = None
        elif line.strip():
            issues.append(('texto_externo', '', number, line))
    if pending:
        issues.append(('cabecalho_sem_bloco', pending[0], pending[1], 'Cabeçalho final sem bloco.'))
    if opened:
        issues.append(('bloco_incompleto', opened['path'], opened['open'], 'Abertura sem cerca de fechamento.'))
    for name, count in Counter(block['path'] for block in blocks if block['path']).items():
        if count > 1:
            header = next(block['header'] for block in blocks if block['path'] == name)
            issues.append(('caminho_duplicado', name, header, f'{count} blocos preservados.'))
    return blocks, issues

def sql_elements(source):
    elements, warnings = [], []
    tokens = []
    def add(kind, start, end):
        elements.append((kind, start, end))
    for match in SQL_TOKEN.finditer(source):
        value = match[0]
        if value.startswith(('--', '/*')):
            add('comentario_sql', *match.span())
        elif match.group('dollar'):
            # Corpos com delimitadores dollar-quoted são conservados no original.
            warnings.append(('corpo_sql_nao_extraido', match.start(), 'Corpo SQL com delimitador de dólar.'))
        else:
            tokens.append(match)
            if value.startswith(("'", "E'", "e'")):
                add('literal_sql', *match.span())

    words = [token[0].upper() for token in tokens]
    for index, word in enumerate(words):
        if word in {'TRUE', 'FALSE'}:
            add('literal_sql', *tokens[index].span())

    def name_end(start):
        if start >= len(tokens) or not IDENTIFIER.fullmatch(tokens[start][0]):
            return None
        end = start + 1
        while end + 1 < len(tokens) and words[end] == '.' and IDENTIFIER.fullmatch(tokens[end + 1][0]):
            end += 2
        return end

    for index, word in enumerate(words):
        if word == 'DEFAULT' and index + 1 < len(tokens):
            match = NUMBER.match(source, tokens[index + 1].start())
            if match:
                add('literal_sql', *match.span())
        if word != 'CREATE':
            continue
        start = index + 1
        while start < len(words) and words[start] in {'OR', 'REPLACE', 'UNIQUE', 'TEMP', 'TEMPORARY', 'UNLOGGED'}:
            start += 1
        if start >= len(words) or words[start] not in {'TABLE', 'TYPE', 'INDEX', 'TRIGGER', 'FUNCTION', 'VIEW'}:
            continue
        object_type = words[start].lower()
        start += 1
        if words[start:start + 3] == ['IF', 'NOT', 'EXISTS']:
            start += 3
        end = name_end(start)
        if end is None:
            warnings.append(('declaracao_sql_nao_lida', tokens[index].start(), f'Declaração de {object_type}.'))
            continue
        kind = {'table': 'tabela_sql', 'type': 'tipo_sql', 'index': 'indice_sql',
                'trigger': 'gatilho_sql', 'function': 'funcao_sql', 'view': 'visao_sql'}[object_type]
        add(kind, tokens[start].start(), tokens[end - 1].end())
        if object_type != 'table':
            continue
        if words[end:end + 1] != ['(']:
            warnings.append(('colunas_sql_nao_lidas', tokens[start].start(), 'Tabela sem lista explícita de colunas.'))
            continue
        depth = 1
        entry = True
        for item in range(end + 1, len(tokens)):
            value = words[item]
            if entry:
                if value == 'CONSTRAINT' and name_end(item + 1):
                    add('restricao_sql', *tokens[item + 1].span())
                elif value not in {'PRIMARY', 'FOREIGN', 'UNIQUE', 'CHECK', 'EXCLUDE', 'LIKE'} and IDENTIFIER.fullmatch(tokens[item][0]):
                    add('coluna_sql', *tokens[item].span())
                entry = False
            if value == '(':
                depth += 1
            elif value == ')':
                depth -= 1
                if not depth:
                    break
            elif value == ',' and depth == 1:
                entry = True
            elif value == ';':
                break
        if depth:
            warnings.append(('colunas_sql_nao_lidas', tokens[start].start(), 'Lista sem fechamento detectável.'))
    return elements, warnings

def language(block):
    extension = PurePosixPath(block['path']).suffix.lower()
    return {'.js': 'JavaScript', '.cjs': 'JavaScript', '.mjs': 'JavaScript',
            '.sql': 'SQL', '.json': 'JSON'}.get(extension, {
                'javascript': 'JavaScript', 'js': 'JavaScript', 'sql': 'SQL', 'json': 'JSON'
            }.get(block['lang'].lower(), 'Outro') if not extension else 'Outro')

def emit():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('origem', type=Path)
    parser.add_argument('destino', type=Path)
    args = parser.parse_args()
    args.destino.mkdir(parents=True, exist_ok=True)
    descriptions, blocks, issues = [], [], []
    for identifier, origin, raw in response_inputs(args.origem):
        lines = raw.decode('utf-8-sig').split('\n')
        lines = [line.removesuffix('\r') for line in lines]
        found, diagnostics = parse_markdown(lines)
        digest = hashlib.sha256(raw).hexdigest()
        descriptions.append(dict(id=identifier, origem=origin, sha256=digest, blocos=len(found)))
        for block in found:
            block.update(id=identifier, origem=origin, sha256=digest, language=language(block))
            blocks.append(block)
        for code, path, line, message in diagnostics:
            issues.append(dict(id=identifier, arquivo=path, linha_resposta=line, codigo=code, detalhe=message))
    if not descriptions:
        parser.error('Nenhuma resposta_original.md encontrada na estrutura esperada.')
    if len({r['id'] for r in descriptions}) != len(descriptions):
        parser.error('IDs de resposta duplicados na origem.')

    javascript = [block['source'] for block in blocks if block['language'] == 'JavaScript']
    run = subprocess.run(['node', str(Path(__file__).with_name('extrair_js.cjs'))],
                         input=json.dumps(javascript), encoding='utf-8', capture_output=True, check=True)
    output = json.loads(run.stdout)
    js_results = iter(output['results'])
    inventory, manifest = [], []
    for block in blocks:
        path, source, code_language = block['path'], block['source'], block['language']
        manifest.append(dict(id=block['id'], arquivo=path, linguagem=code_language,
                             linha_cabecalho=block['header'], linha_abertura=block['open'],
                             linha_fechamento=block['close'], linhas_codigo=block['close'] - block['open'] - 1))
        starts = [0] + [match.end() for match in re.finditer('\n', source)]
        def row(kind, snippet, line, col, end_line, end_col, relative_line='', relative_end=''):
            inventory.append(dict(id=block['id'], origem=block['origem'], sha256=block['sha256'],
                                  arquivo=path, abertura_bloco=block['open'], tipo=kind, trecho=snippet,
                                  linha_arquivo=relative_line, linha_resposta=line, coluna=col,
                                  linha_final_arquivo=relative_end, linha_final_resposta=end_line,
                                  coluna_final_exclusiva=end_col))
        def issue(code, line, message):
            issues.append(dict(id=block['id'], arquivo=path, linha_resposta=line, codigo=code, detalhe=message))
        if path:
            basename = PurePosixPath(path).name
            row('arquivo', basename, block['header'], '', block['header'], '')
            prefix = ''
            for parent in PurePosixPath(path).parts[:-1]:
                prefix = f'{prefix}/{parent}' if prefix else parent
                row('diretorio', prefix, block['header'], '', block['header'], '')
        candidates = []
        if code_language == 'JavaScript':
            result = next(js_results)
            if 'error' in result:
                issue('erro_parse_js', block['open'] + (result['line'] or 1), result['error'])
            else:
                candidates = result['elements']
        elif code_language == 'SQL':
            candidates, warnings = sql_elements(source)
            for status, offset, diagnostic in warnings:
                issue(status, block['open'] + bisect_right(starts, offset), diagnostic)
        elif code_language == 'JSON':
            try:
                json.loads(source)
            except json.JSONDecodeError as error:
                issue('erro_parse_json', block['open'] + error.lineno, error.msg)
            else:
                issue('json_sem_extracao_interna', block['open'], 'Sintaxe verificada. Campos internos para revisão manual.')
        else:
            issue('formato_sem_extracao_interna', block['open'], 'Caminho extraído. Conteúdo para revisão manual.')
        for kind, start, end in sorted({tuple(element) for element in candidates}, key=lambda item: (item[1], item[2], item[0])):
            first, last = bisect_right(starts, start), bisect_right(starts, end)
            row(kind, source[start:end], block['open'] + first, start - starts[first-1] + 1,
                block['open'] + last, end - starts[last-1] + 1, first, last)
    schemas = {
        'inventario': ('id origem sha256 arquivo abertura_bloco tipo trecho linha_arquivo linha_resposta coluna linha_final_arquivo linha_final_resposta coluna_final_exclusiva', inventory),
        'blocos': ('id arquivo linguagem linha_cabecalho linha_abertura linha_fechamento linhas_codigo', manifest),
        'diagnosticos': ('id arquivo linha_resposta codigo detalhe', issues),
        'respostas': ('id origem sha256 blocos', descriptions),
    }
    for name, (fields, rows) in schemas.items():
        write_csv(args.destino / f'{name}.csv', fields.split(), rows)
    print(json.dumps(dict(acorn=output['version'], respostas=len(descriptions), blocos=len(blocks),
                          elementos=len(inventory), tipos=Counter(row['tipo'] for row in inventory),
                          diagnosticos=Counter(row['codigo'] for row in issues)), ensure_ascii=False, indent=2))

if __name__ == '__main__':
    emit()
