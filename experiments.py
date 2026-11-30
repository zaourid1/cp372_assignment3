"""Reproducible experiments: five networks per size, all ordered router pairs."""
import csv, random, time, statistics
from pathlib import Path
from network import Network

def metrics(net):
    rows = [r for router in net.routers.values() for r in router.routing_table.values()]
    valid = [r for r in rows if r['path']]
    return statistics.mean(r['cost'] for r in valid), statistics.mean(len(r['path'])-1 for r in valid), len(rows)

def run():
    import matplotlib.pyplot as plt
    out = Path(__file__).parent / 'results'
    out.mkdir(exist_ok=True)
    records = []
    for n in (10,20,50,100):
        for trial in range(5):
            seed = n*100+trial
            net = Network.generate_random(n,seed)
            t = time.perf_counter(); net.distribute_link_state(); flood = (time.perf_counter()-t)*1000
            t = time.perf_counter()
            for r in net.routers.values(): r.compute_table(net.routers)
            compute = (time.perf_counter()-t)*1000
            cost,hops,entries = metrics(net)
            before = {(a,b):(v['cost'],tuple(v['path'])) for a,r in net.routers.items() for b,v in r.routing_table.items()}
            a,b,w = net.random_failure(random.Random(seed+1))
            t = time.perf_counter(); net.recompute(); update = (time.perf_counter()-t)*1000
            after_cost,after_hops,_ = metrics(net)
            changed = sum(before[(a,b)] != (v['cost'],tuple(v['path'])) for a,r in net.routers.items() for b,v in r.routing_table.items())
            records.append(dict(routers=n,trial=trial,seed=seed,avg_cost=cost,avg_hops=hops,entries=entries,flood_ms=flood,compute_ms=compute,update_ms=update,after_cost=after_cost,after_hops=after_hops,changed_pct=100*changed/entries,failed_link=f'{a}-{b}'))
    def save(name,rows):
        with (out/name).open('w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
    save('trials.csv',records)
    keys=['avg_cost','avg_hops','entries','flood_ms','compute_ms','update_ms','after_cost','after_hops','changed_pct']
    summary=[dict(routers=n,**{k:statistics.mean(r[k] for r in records if r['routers']==n) for k in keys}) for n in (10,20,50,100)]
    save('summary.csv',summary)
    fig,ax=plt.subplots(figsize=(7,3.3)); ax.plot([r['routers'] for r in summary],[r['compute_ms'] for r in summary],marker='o',label='Table computation'); ax.plot([r['routers'] for r in summary],[r['update_ms'] for r in summary],marker='s',label='Full update'); ax.set(xlabel='Routers',ylabel='Milliseconds',title='Routing computation and reconvergence'); ax.legend(); ax.grid(alpha=.25); fig.tight_layout(); fig.savefig(out/'timing.png',dpi=160); plt.close(fig)
    fig,ax=plt.subplots(figsize=(7,3.3)); ax.plot([r['routers'] for r in summary],[r['avg_cost'] for r in summary],marker='o',label='Before failure'); ax.plot([r['routers'] for r in summary],[r['after_cost'] for r in summary],marker='s',label='After failure'); ax.set(xlabel='Routers',ylabel='Mean path cost',title='Effect of a random link failure'); ax.legend(); ax.grid(alpha=.25); fig.tight_layout(); fig.savefig(out/'cost.png',dpi=160); plt.close(fig)
    for r in summary: print(r)
if __name__=='__main__': run()
