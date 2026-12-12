"""Reproduce the published BestModels ranking from a local JSON snapshot."""
import json
from pathlib import Path
from statistics import mean
import sys

def calculate(rows):
    if len({r['org'].casefold() for r in rows}) < 4:
        raise ValueError("Potrzebne cztery niezależne źródła")
    pool = set().union(*(r['scores'] for r in rows))
    models = set()
    for model in pool:
        present = [r for r in rows if model in r['scores']]
        if len(present)*4 >= len(rows)*3 and {r['kind'] for r in present} == {'measurement','opinion'}:
            models.add(model)
    if len(models) < 10:
        raise ValueError("Brak pełnego TOP 10")
    by_model = {m: {'measurement': [], 'opinion': []} for m in models}
    for row in rows:
        scores = row['scores']
        values = sorted(scores[m] for m in models if m in scores)
        if len(values) < 3:
            raise ValueError("Za mało rywali")
        for model in models.intersection(scores):
            value = scores[model]
            wins = values.index(value) + (values.count(value)-1)/2
            by_model[model][row['kind']].append(100*wins/(len(values)-1))
    result = {}
    for model, groups in by_model.items():
        result[model] = round(.75*mean(groups['measurement']) + .25*mean(groups['opinion']),1)
    return sorted(result.items(), key=lambda pair: (-pair[1], pair[0]))

if __name__ == '__main__':
    source = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('2026-12-12.json')
    data = json.loads(source.read_text(encoding='utf-8'))
    for category, rows in data['categories'].items():
        print(category, data['date'])
        if not rows:
            print(data['missing'][category])
            continue
        scores = calculate(rows)
        for model, score in scores:
            rank = 1 + sum(s > score for _,s in scores)
            if rank <= 10:
                print(f'{rank:2}. {model:24} {score:5.1f} pkt')
