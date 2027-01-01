#!/usr/bin/env python3
# #781's rule, as PREREG.md says it.   python3 lab/port/out-781/decide.py
import json,re
A='/home/user/f780/read/keys-%s-%s.txt'; B='/home/user/s781/keys-%s-%s.txt'; T=['S-L0','B-L3','B-L9','L13','L17']; n={'S':0,'R':0}; v={'S':0,'R':0}
for u in ('collective','u0','u1'):
    old=set(); 
    for t in T: old|=set(json.load(open(A%(t,u)))['kinds'])
    st=json.load(open('lab/port/out-780/r/L17-%s.json'%u))
    for a in 'SR':
        d=json.load(open(B%(a,u))); g=[z for k,z in zip(d['kindsNew'],d['newV']) if k not in old]; n[a]+=len(g); v[a]+=sum(g); r=json.load(open('lab/port/out-781/r/%s-%s.json'%(a,u)))
        m=re.findall(r'"aMast":(\d+)',open('lab/port/out-781/%s-%s.log'%(a,u)).read())
        print(u,a,'new',len(g),'grade %.1f'%(sum(g)/max(1,len(g))),'| held',st['held'],'>',r['held'],'| kinds',st['kinds'],'>',r['kinds'],'| skills',st['skills'],'>',r['skills'],'| variety',r['variety'].split()[0],'| mastered',m[-1])
print('RULE new kinds, R over S  %.3f'%(n['R']/n['S']),n,'grade R/S %.3f'%((v['R']/n['R'])/(v['S']/n['S'])))
