import json,re
D=json.load(open('pen/data.json'));st=[];ic=[]
def si(l,v):
    if v not in l:l.append(v)
    return l.index(v)
def f(x): x=round(x,1); return int(x) if x==int(x) else x
def it(i):
    b=[f(i[k]) for k in'xywh']
    if i['t']=='t': return ['t']+b+[si(st,[i['ff'],i['fs'],i['fw'],i['lh'],i['ls'],i['c'],i['u'],i['a']]),i['v']]
    if i['t']=='s':
        v=re.sub(r'(\d+\.\d*?)0+(?=\D)',lambda m:m.group(1).rstrip('.'),i['v']).replace('></path>','/>').replace('></circle>','/>').replace('></rect>','/>');v=re.sub(r' xmlns="[^"]+"','',v)
        return ['s']+b[:2]+[si(ic,v)]
    if i['t']=='i': return ['i']+b+[i['v'],i['n']]
    r=['r']+b+[i.get('f','')]; 
    if 'b' in i:r+=[i['b'][0],i['b'][1]]
    return r+([i['n']] if i['n'] in('Button','Field') and 'b' not in i else [])
H=[[s['n'],f(s['y']),f(s['h']),[it(i) for i in s['items']]] for s in D['home']]
print(json.dumps(st,separators=(',',':')));print('IC');[print(k,v) for k,v in enumerate(ic)];print('H')
for s in H: print(json.dumps(s,separators=(',',':'),ensure_ascii=False))
print('TAPS',json.dumps(D['taps'],separators=(',',':')))
base={json.dumps(it(i),ensure_ascii=False) for i in D['home'][9]['items']}
for k,v in D['contact'].items():
    print('==',k,v[0]['h']);[print(json.dumps(it(i),ensure_ascii=False,separators=(',',':'))) for i in v[0]['items'] if json.dumps(it(i),ensure_ascii=False) not in base]
print(len(st),'styles after')
print(json.dumps(st[-3:]))
