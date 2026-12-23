import json,collections,statistics as st
R=json.load(open('results_orig.json'))
print(collections.Counter((r['w'],r['h']) for r in R).most_common(3))
def chain(r,P):
    if r['faces']==0: return 'NO_FACE'
    if r['second']>=20: return 'MULTIPLE_FACES'
    if r['hpct']<P['h'] or r['hpx']<P['px']: return 'ROAMING_TOO_FAR'
    if r['off']>P['o']: return 'FACE_OFF_CENTER'
    if abs(r['yaw'])>P['y']: return 'HEAD_TURNED_AWAY'
    if abs(r['pitch'])>P['p']: return 'HEAD_TILTED_AWAY'
    if abs(r['roll'])>P['r']: return 'ROLL'
    if r['sharp']<P['s']: return 'TOO_BLURRY'
    if r['bright']<38: return 'TOO_DARK'
    if r['bright']>225: return 'TOO_BRIGHT'
    if r['real']<P['live']: return 'SPOOF'
    return 'PASS'
cur=dict(h=20,px=80,o=25,y=25,p=20,r=20,s=45,live=0.58)
en=[r for r in R if r['kind']=='enrol']; pr=[r for r in R if r['kind']=='search_probe']
# reproduction
M={'SPOOF_DETECTED_PASSIVE_PAD':'SPOOF','MULTIPLE_FACES':'MULTIPLE_FACES'}
ok=sum(chain(r,cur)==M.get(r['code'],r['code']) for r in en); print('enrol reproduced exactly',ok,'/',len(en))
print(collections.Counter((r['code'],chain(r,cur)) for r in en if chain(r,cur)!=M.get(r['code'],r['code'])).most_common(12))
ok=sum(chain(r,cur)==M.get(r['code'],r['code']) for r in pr if r['code']); print('search reproduced',ok,'/',sum(1 for r in pr if r['code']))
def q(v):
    v=sorted(v); return 'min %.1f p25 %.1f med %.1f p75 %.1f max %.1f'%(v[0],v[len(v)//4],st.median(v),v[3*len(v)//4],v[-1])
for c in ('HEAD_TILTED_AWAY','ROAMING_TOO_FAR','FACE_OFF_CENTER','SPOOF_DETECTED_PASSIVE_PAD'):
    g=[r for r in en if r['code']==c and r['faces']]
    print('\n',c,len(g))
    for k,f in (('hpct',1),('hpx',1),('off',1),('pitch',abs),('yaw',abs),('real',1),('bright',1),('sharp',1)):
        print('  ',k,q([(f(r[k]) if f!=1 else r[k]) for r in g]))
sets={'current':cur,
 'A pitch30':{**cur,'p':30},'A2 pitch35':{**cur,'p':35},
 'B A2+h15%/60px+off35':{**cur,'p':35,'h':15,'px':60,'o':35},
 'C B+yaw35':{**cur,'p':35,'h':15,'px':60,'o':35,'y':35},
 'D C+live0.50':{**cur,'p':35,'h':15,'px':60,'o':35,'y':35,'live':0.50},
 'E C+live0.40':{**cur,'p':35,'h':15,'px':60,'o':35,'y':35,'live':0.40},
 'F gates off+live0.58':{**cur,'p':90,'h':0,'px':0,'o':100,'y':90,'r':90}}
for name,L in (('ENROL (171)',en),('SEARCH probes (59)',pr)):
    print('\n',name)
    for n,P in sets.items():
        c=collections.Counter(chain(r,P) for r in L); print(f'{n:24} PASS={c["PASS"]:3}',{k:v for k,v in c.items() if k!='PASS'})
