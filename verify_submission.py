"""Verify the delivered analysis and report packages without printing identifiers."""
from pathlib import Path
from collections import defaultdict, Counter
from hashlib import sha256
import csv, json, math, re, zipfile, xml.etree.ElementTree as xml, itertools
import numpy as np

base=Path(__file__).resolve().parent
def read(path,enc='utf-8-sig'):
    with (base/path).open(encoding=enc,newline='') as stream:
        return list(csv.DictReader(stream))
def check(test,what):
    if not test:
        raise ValueError('Verification failed at '+what)
    print('PASS  '+what)
def data(name):return read('Evidence/'+name+'.csv')

a,b=[read('../References/cbc -- '+str(year)+'.csv',enc) for year,enc in [(2025,'utf-8-sig'),(2026,'cp1252')]]
selected=set(np.random.RandomState(42).choice(sorted({r['VisitCode'] for r in a}),887,replace=False))
rows=[r for r in a if r['VisitCode'] in selected]+b
v={r['VisitCode'] for r in rows}
pid={r['PID'] for r in rows}
check((len(rows),len(v),len(pid))==(38211,1736,1691),'independent whole-visit selection and PID count')
bykey=defaultdict(list)
for r in rows:bykey[r['VisitCode'],r['ParameterName']].append(r)
exceptions=set()
common={p for p,n in Counter(p for _,p in bykey).items() if n>=.99*len(v)}
events=defaultdict(set)
usable=defaultdict(dict)
for (visit,field),items in bykey.items():
    if len(items)>1 or items[0]['AbNormal']=='N/A':
        exceptions.add(visit)
        continue
    r=items[0]
    assert math.isfinite(float(r['Value']))
    usable[visit][field]=r['AbNormal']
    if r['AbNormal'] in ['H','L']:
        key={'Haemoglobin (Hb)':'Hb','Haematocrit (PCV)':'PCV'}.get(field,field)
        events[key+' '+r['AbNormal']].add(visit)
exceptions.update(x for x in v if any((x,p) not in bykey for p in common))
queue=read('Private/ReviewQueue.csv')
check(len(queue)==len(exceptions)==38 and {r['VisitCode'] for r in queue}==exceptions and 'PID' not in queue[0],'restricted review queue reconciles to source')
check(sum(map(len,usable.values()))==38039,'usable results after quality exclusions')
origins={}
for x,y in itertools.permutations(events,2):
    joint=len(events[x]&events[y])
    s=joint/len(v)
    conf=joint/len(events[x])
    lift=conf*len(v)/len(events[y])
    if s>=.05 and conf>=.60 and lift>=1.5:
        origins[x,y]=joint,s,conf,lift
rules=data('Rules')
assert len(rules)==len(origins)==17
for r in rules:
    vals=origins[r['Antecedent'],r['Consequent']]
    assert all(math.isclose(float(r[k]),val) for k,val in zip(['Joint','Support','Confidence','Lift'],vals))
check(len(set(r['Pair'] for r in rules))==14,'independent set intersections reproduce every association metric')
eligible=[d for d in usable.values() if all(k in d for k in ['Haemoglobin (Hb)','RBC','MCV','RDW','WBC','Platelets'])]
check(len(eligible)==1710 and sum(d['Haemoglobin (Hb)']=='L' for d in eligible)==250,'model eligibility and class counts')
folds=data('Folds')
for r in data('Models'):
    sub=[f for f in folds if f['Model']==r['Model']]
    assert len(sub)==5 and all(int(f['Overlap'])==0 for f in sub)
    counts=[sum(int(f[k]) for f in sub) for k in ['TN','FP','FN','TP']]
    assert counts==[int(r[k]) for k in ['TN','FP','FN','TP']] and sum(counts)==1710
    tn,fp,fn,tp=counts
    assert tp+fn==250
    for k,val in {'BalancedAccuracy':(tn/(tn+fp)+tp/(tp+fn))/2,'Recall':tp/250,'Precision':tp/max(tp+fp,1),'Accuracy':(tp+tn)/1710}.items():
        assert math.isclose(float(r[k]),val)
check(len(folds)==15,'all fold totals, overlap checks, confusion matrices and pooled metrics')
book=json.loads((base/'Al_Sultan_Labs_Graduation_Project.ipynb').read_text(encoding='utf8'))
cc=[c for c in book['cells'] if c['cell_type']=='code']
check([c['execution_count'] for c in cc]==list(range(1,10)) and all(c['outputs'] and not any(o['output_type']=='error' for o in c['outputs']) for c in cc),'sequential error-free notebook outputs')
outputs=json.dumps([c['outputs'] for c in cc],ensure_ascii=False)
check(not any(x in outputs for x in v|pid if len(x)>=7) and all(k not in outputs for k in ['C:\\Users','VisitCode,PID']),'notebook output scan for long identifiers and local paths')
for f in ['CBC.pbix','CBC_Defense.pptx','CBC_Report.docx']:
    with zipfile.ZipFile(base/f) as z:
        check(z.testzip() is None,f+' archive integrity')
        names=z.namelist()
        for n in names:
            if n.endswith(('.xml','.rels')):xml.fromstring(z.read(n))
        if f.endswith('pbix'):
            pages=[json.loads(z.read(n))['displayName'] for n in names if n.endswith('/page.json')]
            visuals=[json.loads(z.read(n))['visual'] for n in names if n.endswith('/visual.json')]
            assert z.getinfo('DataModel').file_size>10000
            assert sorted(pages)==['01 Patterns','02 Classification','03 Review']
            assert len(visuals)==18 and all(t in json.dumps(visuals) for t in ['ClassifierResults','Patterns','Workload','Exceptions'])
            check(all(k not in json.dumps(visuals) for k in ['VisitCode','PID']),'PBIX model, 3 pages and 18 visual containers')
        if f.endswith('pptx'):
            assert len([n for n in names if re.fullmatch(r'ppt/slides/slide\d+.xml',n)])==12
            assert len([n for n in names if re.fullmatch(r'ppt/notesSlides/notesSlide\d+.xml',n)])==12
            check(sum(n.endswith('.xlsx') for n in names)==2,'12 slides with notes and two embedded chart workbooks')
        if f.endswith('docx'):
            t=''.join(xml.fromstring(z.read('word/document.xml')).itertext())
            with zipfile.ZipFile(base.parent/'References'/'Documentation Template.docx') as source:
                w='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
                template=xml.fromstring(source.read('word/document.xml'))
                titles=[''.join(p.itertext()) for p in template.iter(w+'p') if any(q.get(w+'val')=='Heading1' for q in p.iter(w+'pStyle'))]
            check(len(titles)==13 and all(h in t for h in titles) and 'Abdallah Najeeb' in t and '202210159' in t and '[Project Name]' not in t,'all 13 template headings and confirmed author details')
for f in (base/'PowerBI').rglob('*'):
    if f.suffix in ['.json','.pbip','.pbir','.pbism','.bim'] and '.pbi' not in f.parts:
        json.loads(f.read_text(encoding='utf-8-sig'))
model=(base/'PowerBI/CBC.SemanticModel/model.bim').read_text(encoding='utf8')
check(not any(k in model for k in ['PID','VisitCode','File.Contents','Web.Contents']) and model.count('Table.FromRows')==4,'aggregate-only PBIP definitions')
print('All verification checks completed.')

