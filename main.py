import json,os,re
M={'hap':'yay','sad':'hug','tir':'nap','anx':'calm','ang':'vent','exc':'hype','lon':'alone','bor':'game'}
def w(s):return re.findall(r'\w+',s)
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(O,exist_ok=1)
for f in os.listdir(I):
 if f[-3:]=='.in':
  d=json.load(open(I+'/'+f));m=d['message'];v=w(m);g={x.lower()for x in v if len(x)>2};r=[]
  for h in d['history']:
   if h[:6]=='user: ':
    k=w(h[6:]);a={x.lower()for x in k}
    if g&a:r+=[x for x in k if x[0].isupper()and x!='I']
  p=f"Oh {d['name']}, {M[d['mood'][:3]]}!"+(' '+', '.join(r)+'.'if r else'')+' Always.'
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':['met '+x for x in v if x[0].isupper()and x!='I']})+'\n')
