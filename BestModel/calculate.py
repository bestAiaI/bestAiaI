"""Reproduce the published BestModel ranking from a local JSON snapshot."""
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

"""Derived BestModel scores from published quality points and standard API prices."""
from math import isfinite
from decimal import Decimal as D
def derive(quality,data):
    def top(rows):
        return dict((m,v) for m,v in rows if v>=rows[9][1])
    groups=[top(quality[k]) for k in ('creation','engineering','agents')]
    p=data['pricing']
    if p['checked']!=data['date'] or set(groups[2])!=set(p['rates']):
        raise ValueError('Sprawdź datę i pełną listę stawek TOP 10 automatyzacji')
    mapping=dict(data.get('platforms',{}))
    costs={}
    for m,(platform,i,o) in p['rates'].items():
        if not platform.strip() or platform not in p['sources'] or not all(type(v) in (float,int) and isfinite(v) and v>0 for v in (i,o)):
            raise ValueError('Niepełny cennik API')
        mapping[m]=platform
        costs[m]=(4*D(str(i))+D(str(o)))/100
    ratios={m:D(str(v))/costs[m] for m,v in groups[2].items()}
    leader=max(ratios.values())
    value=sorted(((m,float(round(100*r/leader,1))) for m,r in ratios.items()),key=lambda x:(-x[1],x[0]))
    groups.append(dict(value))
    tools={}
    for name in set(mapping[m] for m in groups[2]):
        parts=[max((v for m,v in group.items() if mapping.get(m)==name),default=0) for group in groups]
        tools[name]=(round(sum(parts),1),parts)
    return value,sorted(tools.items(),key=lambda x:(-x[1][0],x[0])),costs,ratios

if __name__ == '__main__':
    source = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('2026-12-12.json')
    data = json.loads(source.read_text(encoding='utf-8'))
    quality = {key:calculate(rows) for key,rows in data['categories'].items()}
    value,tools,costs,ratios = derive(quality,data)
    print('BestModel',data['date'])
    for platform,(score,parts) in tools:
        print(platform,score,parts)
    for category, scores in dict(quality,value=value).items():
        print(category)
        for model, score in scores:
            rank = 1 + sum(s > score for _,s in scores)
            if rank <= 10:
                price = f' {costs[model]} USD, {ratios[model]:.2f} pkt/USD' if category=='value' else ''
                print(f'{rank:2}. {model:24} {score:5.1f} pkt{price}')
