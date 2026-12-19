from model import items, recipes, rolls, price, craft, odds, efficiency, F, D
from collections import Counter
expected={
'Dropper':[3236260723,3412466621,1500968020,1100347594,457547221,2307192320,2307192320,2307192320,2307192320,2307192320,2307192320],
'Upgrader':[2384255681,1012779698,2537895292,2537895292,2537895292,1932410979,1307519983,3136528331,2558872377,2155661854,783467897],
'Conveyor':[1147101717,2516984341,3402008960,3402008960,3402008960,3402008960,3402008960,2515679779,3402008960,3402008960,3402008960],
'Decoration':[995361157,1262710328]+[2858485756]*9,
'Furnace':[1429589860,3803283217,1039434748,1039434748,1039434748,1206083201]+[1039434748]*5}
def checksum(s):
    h=0
    for c in s: h=(31*h+ord(c))%2**32
    return h
assert Counter(i['type'] for i in items.values())==dict(Dropper=41,Upgrader=86,Furnace=16,Conveyor=27,Decoration=32)
for kind in expected:
    group=[x for x in items.values() if x['type']==kind]
    for key,want in zip('id size cash_per_ore interval_s ore_size multi additive speed max_uses min_cash max_cash'.split(),expected[kind]):
        assert checksum('|'.join(x[key] for x in group))==want,(kind,key)
assert {k for k,v in items.items() if v['batch']=='2'}=={'amethyst-dropper','aerosol-dropper','mammoth-dropper'}
assert len(recipes)==16 and len(rolls)==30 and rolls.keys()<=items.keys()
for k in recipes: assert craft(k)[0]>0
assert craft('netrozite-dropper')[0]==77000
assert craft('netrozite-dropper',stock={'painite-goliath':1})[0]==68300
assert odds('plasma-upgrader',1,2)==(F(1,3),F(5,9),F(2,3))
assert odds('electric-overdrive',74,1)[0]==0<odds('electric-overdrive',75,1)[0]
assert price(1)==25000 and price(8)==D('409e18') and price(26)==D('5.1e22')
assert price(700)==D('1e48') and price(1001)==price(1002)==D('1e51')
assert all(price(i)<=price(i+1) for i in range(1,1002))
assert efficiency(2,1,2,12)[2]==4 and efficiency(2,2,2)[2] is None
print('PASS | 55 source column checks | 202 items | 16 recipes | 30 rolls | price, odds, efficiency and inventory checks')
