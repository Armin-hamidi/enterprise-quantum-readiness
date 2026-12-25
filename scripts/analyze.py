"""Offline scenario analysis of synthetic inventory. No network or external targets."""
import csv
from pathlib import Path
from collections import Counter
ROOT = Path(__file__).resolve().parents[1]

def load(root=ROOT):
    with (root/'inventory/cryptographic-inventory.csv').open() as f:
        rows=list(csv.DictReader(f))
    ids={r['asset_id'] for r in rows}
    if len(ids)!=len(rows): raise ValueError('Duplicate asset ID')
    graph={r['asset_id']:set(filter(None,r['dependencies'].split(';'))) for r in rows}
    for r in rows:
        if r['function'] not in {'confidentiality','integrity','symmetric','unknown'}: raise ValueError('Invalid function')
        for k in ('impact','exposure','migration_years'):
            if not 1<=int(r[k])<=5: raise ValueError(k)
        if int(r['horizon_years'])<0: raise ValueError('Negative horizon')
        if not graph[r['asset_id']]<=ids: raise ValueError('Unknown dependency')
    with (root/'inventory/dependencies.csv').open() as f:
        edges={(r['consumer'],r['provider']) for r in csv.DictReader(f)}
    if edges!={(a,b) for a,bs in graph.items() for b in bs}: raise ValueError('Edge files disagree')
    return rows,graph

def provider_order(graph):
    remaining={a:set(bs) for a,bs in graph.items()}; order=[]
    while remaining:
        ready=sorted(a for a,bs in remaining.items() if not bs)
        if not ready: raise ValueError('Dependency cycle requires staged design')
        order.extend(ready)
        for a in ready: del remaining[a]
        for bs in remaining.values(): bs.difference_update(ready)
    return order

def consumers(graph):
    provider_order(graph)
    result={a:set() for a in graph}
    for a in graph:
        seen=set(); stack=list(graph[a])
        while stack:
            b=stack.pop()
            if b not in seen:
                seen.add(b); stack.extend(graph[b]); result[b].add(a)
    return result

def score(r, count, q):
    if r['function']=='symmetric': return None,'review-symmetric',None
    i,e,m,h=(int(r[k]) for k in ('impact','exposure','migration_years','horizon_years'))
    x=h+m if r['function']=='confidentiality' else m
    u=5 if r['function']=='unknown' or x>=q else 3 if x>=q-3 else 1
    s=round(7*i+4*e+6*u+3*min(5,count),1)
    return s, 'critical' if s>=80 else 'high' if s>=65 else 'medium' if s>=45 else 'low',u

def write(path, headers, rows):
    with path.open('w',newline='') as f:
        writer=csv.writer(f); writer.writerow(headers); writer.writerows(rows)

def run(root=ROOT):
    rows,g=load(root); reach=consumers(g); order=provider_order(g); byid={r['asset_id']:r for r in rows}
    out=root/'results'; out.mkdir(exist_ok=True)
    allrows=[]
    for q in (5,10,15):
        subset=[]
        for r in rows:
            a=r['asset_id']; s,level,u=score(r,len(reach[a]),q)
            subset.append([q,a,r['service'],s,level,u,len(reach[a]),r['readiness'],r['proposed_action']])
        allrows.extend(sorted(subset,key=lambda v:(v[3] is None,-(v[3] or 0),v[1])))
    headers=['scenario_years','asset_id','service','score','priority','urgency','transitive_consumers','readiness','action']
    write(out/'scenario-scores.csv',headers,allrows)
    baseline=[r for r in allrows if r[0]==10]
    write(root/'risk/migration-priorities.csv',headers,baseline)
    centrality=sorted(reach,key=lambda a:(-len(reach[a]),a))
    write(out/'dependency-centrality.csv',['asset_id','service','transitive_consumers','consumer_ids'],[[a,byid[a]['service'],len(reach[a]),';'.join(sorted(reach[a]))] for a in centrality])
    write(out/'provider-first-order.csv',['sequence','asset_id','service'],[[i,a,byid[a]['service']] for i,a in enumerate(order,1)])
    lines=['# Computed scenario results','','Synthetic model output, not measured enterprise risk.','','| Scenario (years) | Critical | High | Medium | Low | Symmetric review |','|---|---:|---:|---:|---:|---:|']
    for q in (5,10,15):
        n=Counter(r[4] for r in allrows if r[0]==q)
        lines.append('| '+str(q)+' | '+' | '.join(str(n[k]) for k in ('critical','high','medium','low','review-symmetric'))+' |')
    lines+=['','## Highest ranked uses (10-year scenario)','','| Asset | Service | Score | Readiness |','|---|---|---:|---|']+[f'| {r[1]} | {r[2]} | {r[3]} | {r[7]} |' for r in baseline[:8]]
    lines+=['','## Shared providers','','| Asset | Service | Transitive consumers |','|---|---|---:|']+[f'| {a} | {byid[a]["service"]} | {len(reach[a])} |' for a in centrality[:5]]
    lines+=['','Ranking does not override dependency order. See raw CSVs for all assets.']
    (out/'summary.md').write_text('\n'.join(lines)+'\n')
    (out/'dependency-graph.md').write_text('# Synthetic dependency graph\n\nConsumer to provider.\n\n```mermaid\nflowchart LR\n'+'\n'.join(f'  {a}["{a} {byid[a]["service"]}"]' for a in g)+'\n'+'\n'.join(f'  {a} --> {b}' for a,bs in g.items() for b in sorted(bs))+'\n```\n')
    print(f'Analyzed {len(rows)} uses and {sum(map(len,g.values()))} edges; 3 scenarios.')

if __name__=='__main__': run()
