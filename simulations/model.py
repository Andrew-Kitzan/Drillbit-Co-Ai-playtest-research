"""Offline models of the wiki snapshot. No game or network access."""
from pathlib import Path
import csv
from collections import Counter
from decimal import Decimal as D, ROUND_HALF_UP, localcontext
from fractions import Fraction as F

def table(name, key='id'):
    with (Path(__file__).resolve().parents[1]/'database'/(name+'.csv')).open() as f:
        rows=list(csv.DictReader(f))
    data={r[key]:r for r in rows}
    if len(data)!=len(rows): raise ValueError('duplicate key')
    return data

items=table('items')
recipes=table('recipes','output')
rolls=table('rolls')
weights=dict(I=8,II=7,III=6,IV=5,X=4)

def craft(target, count=1, stock=None):
    """Return crystals and missing leaf items. One output per craft assumed."""
    inventory=Counter(stock or {})
    missing=Counter()
    def need(i,n,ancestors):
        if i not in items or i in ancestors: raise ValueError(i)
        take=min(n,inventory[i])
        inventory[i]-=take
        n-=take
        if not n: return 0
        if i not in recipes:
            missing[i]+=n
            return 0
        rec=recipes[i]
        cost=n*int(rec['crystals'])
        for pair in rec['ingredients'].split():
            qty,part=pair.split(':')
            cost+=need(part,n*int(qty),ancestors|{i})
        return cost
    return need(target,count,set()),dict(missing)

def price(life):
    if type(life)!=int or life<1: raise ValueError(life)
    if life<=7: return D('25e3 25e6 50e9 100e12 25e15 25e18 250e18'.split()[life-1])
    with localcontext() as ctx:
        ctx.prec=60
        if life<=25:
            v=D('250e18')+D('1.75e21')*(life-6)/22
        elif life<=700:
            a=1/(1+D('4.5').exp())
            b=1/(1+(D('4.5')-D(9)*(life-26)/674).exp())
            v=D('5.1e22')*(D('1e48')/D('5.1e22'))**((b-a)/(1-2*a))
        else:
            v=D('1e48')*D(1000)**(D(min(life-700,301))/301)
        return v.quantize(D(1).scaleb(v.adjusted()-2),rounding=ROUND_HALF_UP)

def odds(i,life,slots):
    if i not in rolls or life<1 or slots<1: raise ValueError()
    pool={k:weights[r['tier']] for k,r in rolls.items() if int(r['life'])<=life}
    p=F(pool.get(i,0),sum(pool.values()))
    return p,1-(1-p)**slots,p*slots

def efficiency(m,w,length,speed=None,support=0):
    seconds=3*length/speed if speed else None
    return m**(1/length),m**(1/(w*length+support)),m**(1/seconds) if seconds else None

if __name__=='__main__':
    print('Netrozite from scratch',craft('netrozite-dropper'))
    print('Life 1 Plasma, two independent slots',odds('plasma-upgrader',1,2))
    for life in (1,7,8,25,26,700,701,1001):
        print(life,price(life))
