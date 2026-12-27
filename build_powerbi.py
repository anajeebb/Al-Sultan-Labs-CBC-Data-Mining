"""Rebuild the local aggregate-only Power BI project from the executed notebook outputs."""
from pathlib import Path
import json,csv,hashlib,math
home=Path(__file__).resolve().parent
bi=home/'PowerBI'
rp=bi/'CBC.Report'
sm=bi/'CBC.SemanticModel'
defs=rp/'definition'
schema='https://developer.microsoft.com/json-schemas/fabric/item/'
def write(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,indent=2,ensure_ascii=False),encoding='utf8')
def obj(kind,version,**rest):
    return {'$schema':schema+'report/definition/'+kind+'/'+version+'/schema.json',**rest}
def read(name):
    with (home/'Evidence'/(name+'.csv')).open(encoding='utf8') as f:
        return list(csv.DictReader(f))
def ident(name): return hashlib.sha1(name.encode()).hexdigest()[:20]
write(bi/'CBC.pbip',{'$schema':'https://developer.microsoft.com/json-schemas/fabric/pbip/pbipProperties/1.0.0/schema.json','version':'1.0','artifacts':[{'report':{'path':'CBC.Report'}}],'settings':{'enableAutoRecovery':True}})
write(rp/'definition.pbir',{'$schema':schema+'report/definitionProperties/2.0.0/schema.json','version':'4.0','datasetReference':{'byPath':{'path':'../CBC.SemanticModel'}}})
write(sm/'definition.pbism',{'version':'1.0','settings':{}})
write(defs/'version.json',{'$schema':schema+'report/definition/versionMetadata/1.0.0/schema.json','version':'2.0.0'})
write(defs/'report.json',obj('report','2.0.0',themeCollection={'baseTheme':{'name':'CY24SU06','reportVersionAtImport':'5.55','type':'SharedResources'}},settings={'useStylableVisualContainerHeader':True,'useEnhancedTooltips':True}))
tables=[]
fields={}
def table(name,columns,rows,measures):
    types={'s':('string','text'),'i':('int64','Int64.Type'),'d':('double','number'),'p':('double','number')}
    def fmt(t):return {'p':'0.00%','i':'#,0','d':'0.00','s':None}[t]
    def val(x,t):
        if t=='s':return '"'+str(x).replace('"','""')+'"'
        assert math.isfinite(float(x))
        return str(int(x)) if t=='i' else str(round(float(x),10))
    headers=', '.join('#"'+key+'" = '+types[t][1] for key,t in columns.items())
    data=',\n'.join('{'+', '.join(val(x,t) for x,t in zip(row,columns.values()))+'}' for row in rows)
    names=', '.join('"'+key+'"' for key in columns)
    convert=', '.join('{"'+key+'", '+(types[t][1] if t=='i' else 'type '+types[t][1])+'}' for key,t in columns.items())
    exp='let\n    Source = Table.FromRows({\n'+data+'\n}, {'+names+'}),\n    Typed = Table.TransformColumnTypes(Source, {'+convert+'}, "en-US")\nin\n    Typed'
    cols=[dict(name=k,dataType=types[t][0],sourceColumn=k,summarizeBy='none',**({'formatString':fmt(t)} if fmt(t) else {})) for k,t in columns.items()]
    ms=[dict(name=k,expression=v[0],formatString=fmt(v[1])) for k,v in measures.items()]
    fields[name]={**{k:'Column' for k in columns},**{k:'Measure' for k in measures}}
    tables.append(dict(name=name,columns=cols,partitions=[dict(name=name,mode='import',source=dict(type='m',expression=exp.splitlines()))],measures=ms))
rules=read('Rules')
models=read('Models')
quality=read('Review')
burden=read('Burden')
assert len(rules)==17 and sum(int(r['Visits']) for r in quality)==38
table('Patterns',{'Rule':'s','Joint':'i','Base A':'i','Base B':'i','Support':'p','Confidence':'p','Lift':'d'},
 [[r['Antecedent']+' → '+r['Consequent'],*[r[k] for k in ['Joint','BaseA','BaseB','Support','Confidence','Lift']]] for r in rules],
 {'Rule lift':('MAX(\'Patterns\'[Lift])','d')})
table('ClassifierResults',{'Model':'s','Balanced accuracy':'p','Precision':'p','Recall':'p','TN':'i','FP':'i','FN':'i','TP':'i'},
 [[r[k] for k in ['Model','BalancedAccuracy','Precision','Recall','TN','FP','FN','TP']] for r in models],
 {'Low flags found':("SUM('ClassifierResults'[TP])",'i'),'Low flags missed':("SUM('ClassifierResults'[FN])",'i')})
table('Exceptions',{'Review reason':'s','Visits':'i'},[[r['Category'],r['Visits']] for r in quality],
 {'Visits for review':("SUM('Exceptions'[Visits])",'i')})
table('Workload',{'Flags per visit':'s','Visits':'i'},[[r['Band'],r['Visits']] for r in burden],
 {'Visit count':("SUM('Workload'[Visits])",'i')})
write(sm/'model.bim',dict(name='CBC',compatibilityLevel=1567,model=dict(culture='en-US',defaultPowerBIDataSourceVersion='powerBI_V3',sourceQueryCulture='en-US',tables=tables)))
pages=[]
def page(label,heading,sub,foot):
    global current,i
    current=ident(label)
    pages.append(current)
    write(defs/'pages'/current/'page.json',obj('page','2.0.0',name=current,displayName=label,displayOption='FitToPage',height=720,width=1280))
    i=0
    textbox(heading,30,14,1220,62,28,'#113448',True)
    textbox(sub,30,78,1220,54,15,'#146864')
    textbox(foot,30,646,1220,70,13,'#3E5766')
def visual(x,y,w,h,v):
    global i
    i+=1
    name=ident(current+str(i))
    assert x+w<=1280 and y+h<=720
    write(defs/'pages'/current/'visuals'/name/'visual.json',obj('visualContainer','2.1.0',name=name,position=dict(x=x,y=y,width=w,height=h,z=i,tabOrder=i),visual=v))
def textbox(text,x,y,w,h,size,color,bold=False):
    style=dict(fontSize=str(size)+'pt',color=color,fontFamily='Segoe UI',fontWeight='bold' if bold else 'normal')
    runs=[dict(value=text,textStyle=style)]
    visual(x,y,w,h,dict(visualType='textbox',objects=dict(general=[dict(properties=dict(paragraphs=[dict(textRuns=runs)]))])))
def expr(tab,col):
    return {fields[tab][col]:{'Expression':{'SourceRef':{'Entity':tab}},'Property':col}}
def show(tab,typ,roles,x,y,w,h,sort=None):
    query={}
    for role,cols in roles.items():
        query[role]=dict(projections=[dict(field=expr(tab,k),queryRef=tab+'.'+k,nativeQueryRef=k) for k in cols])
    cfg=dict(queryState=query)
    if sort:cfg['sortDefinition']=dict(sort=[dict(field=expr(tab,sort),direction='Descending')])
    v=dict(visualType=typ,query=cfg,drillFilterOtherVisuals=True)
    if typ=='tableEx':
        v['objects']={'values':[{'properties':{'fontSize':{'expr':{'Literal':{'Value':'12D'}}}}}],'total':[{'properties':{'totals':{'expr':{'Literal':{'Value':'false'}}}}}]}
    visual(x,y,w,h,v)
def grid(t,x,y,w,h,sort=None):
    show(t,'tableEx',{'Values':[k for k,v in fields[t].items() if v=='Column']},x,y,w,h,sort)
def chart(t,cat,meas,x,y,w,h):
    show(t,'clusteredBarChart',{'Category':[cat],'Y':[meas]},x,y,w,h,meas)
page('01 Patterns','Which recorded flags occur together?','1,736 visits   •   17 rules across 14 pairs   •   Minimum support 5%, confidence 60% and lift 1.5',
     'L means low and H means high. Select a bar to inspect the rule. Joint counts include both flags. Direction changes confidence.')
chart('Patterns','Rule','Rule lift',26,135,535,505)
grid('Patterns',570,135,687,505,'Lift')
page('02 Classification','How well do the models reproduce low Hb flags?','1,710 eligible visits   •   250 low flags   •   Five grouped folds with no patient ID overlap',
     'The majority model makes no positive calls, so its precision is undefined and displayed as zero. Both fitted models make 165 errors.')
chart('ClassifierResults','Model','Low flags found',32,140,593,295)
chart('ClassifierResults','Model','Low flags missed',650,140,590,295)
grid('ClassifierResults',180,455,945,180)
page('03 Review','Which visits need a source check?','38 distinct visits for review (2.19%)   •   Nine repeated MCV entries take priority',
     'The review groups are mutually exclusive. Use the restricted local queue to find visit codes. A missing common parameter requires verification.')
chart('Exceptions','Review reason','Visits for review',25,140,635,310)
chart('Workload','Flags per visit','Visit count',680,140,570,310)
grid('Exceptions',40,460,603,180)
grid('Workload',756,460,465,180)
write(defs/'pages'/'pages.json',obj('pagesMetadata','1.0.0',pageOrder=pages,activePageName=pages[0]))
print(len(pages),'pages,',len(tables),'aggregate tables')

