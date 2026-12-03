"""Compara fichas cegas e, quando fornecida, a referência humana conferida."""
import argparse
from collections import Counter
import csv
import json

CATEGORIES = ('C0', 'C1', 'C2', 'C3')
TRIAGE = ('SIM', 'NAO', '')

def load_rows(path, category_field, triage_fields=False):
    rows = {}
    with open(path, encoding='utf-8-sig', newline='') as file:
        reader = csv.DictReader(file)
        columns = {'id', category_field}
        if triage_fields:
            columns.add('candidato')
        if not columns <= set(reader.fieldnames or []):
            raise ValueError(f'Faltam colunas em {path}: {columns - set(reader.fieldnames or [])}')
        for row in reader:
            identifier = row['id'].strip()
            label = row[category_field].strip().upper()
            candidate = (row.get('candidato') or '').strip().upper().replace('Ã', 'A')
            if not identifier or identifier in rows:
                raise ValueError(f'ID vazio ou duplicado em {path}: {identifier!r}')
            if label and label not in CATEGORIES:
                raise ValueError(f'Categoria desconhecida em {identifier}: {label}')
            if candidate not in TRIAGE:
                raise ValueError(f'Triagem desconhecida em {identifier}: {candidate}')
            rows[identifier] = (label, candidate)
    return rows

def ratio(top, bottom):
    return top / bottom if bottom else None

def agreement(left, right):
    pairs = [(left[key][0], right[key][0]) for key in sorted(left.keys() & right.keys())
             if left[key][0] and right[key][0]]
    count = len(pairs)
    matrix = Counter(pairs)
    observed = ratio(sum(matrix[cat, cat] for cat in CATEGORIES), count)
    marginals_left = Counter(a for a, _ in pairs)
    marginals_right = Counter(b for _, b in pairs)
    expected = ratio(sum(marginals_left[cat] * marginals_right[cat] for cat in CATEGORIES), count ** 2)
    kappa = ratio(observed - expected, 1 - expected) if expected is not None else None
    return dict(pares_utilizados=count, ids_sem_par_completo=len(left.keys() | right.keys()) - count,
                concordancia_bruta=observed, kappa_cohen_nao_ponderado=kappa,
                matriz={a: {b: matrix[a, b] for b in CATEGORIES} for a in CATEGORIES})

def screening(evaluation, reference):
    counts = Counter()
    for key, (label, _) in reference.items():
        candidate = evaluation.get(key, ('', ''))[1]
        if not label or not candidate:
            counts['sem_par_de_triagem'] += 1
            continue
        if label == 'C1':
            counts['ambiguos_presentes'] += 1
            counts['ambiguos_encaminhados'] += candidate == 'SIM'
        elif label == 'C0':
            counts['FP' if candidate == 'SIM' else 'VN'] += 1
        else:
            counts['VP' if candidate == 'SIM' else 'FN'] += 1
    return dict(contagens=dict(counts),
                sensibilidade=ratio(counts['VP'], counts['VP'] + counts['FN']),
                especificidade=ratio(counts['VN'], counts['VN'] + counts['FP']),
                taxa_encaminhamento_c1=ratio(counts['ambiguos_encaminhados'], counts['ambiguos_presentes']))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ficha_1')
    parser.add_argument('ficha_2')
    parser.add_argument('--referencia', help='CSV consolidado, com id e categoria humana conferida')
    args = parser.parse_args()
    try:
        first = load_rows(args.ficha_1, 'categoria', True)
        second = load_rows(args.ficha_2, 'categoria', True)
        output = {'concordancia': agreement(first, second)}
        if args.referencia:
            reference = load_rows(args.referencia, 'categoria')
            output['referencia'] = {
                label: {'triagem': screening(evaluation, reference),
                        'classificacao': agreement({key: evaluation.get(key, ('', '')) for key in reference}, reference)}
                for label, evaluation in [('ficha_1', first), ('ficha_2', second)]
            }
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(output, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
