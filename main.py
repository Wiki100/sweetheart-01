import json,os,re
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
def w(s):return re.findall(r'\w+',s)
def n(s):return[x for x in w(s)if x[0].isupper()and x!='I']
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(O,exist_ok=True)
for f in os.listdir(I):
 if f.endswith('.in'):
  d=json.load(open(I+'/'+f));m=d['message'];g={x.lower()for x in w(m)};r=[]
  for h in d['history']:
   if h[:6]=='user: ':
    t=h[6:];a={x.lower()for x in w(t)}
    if any(len(x)>2and x in a for x in g):
     r+=[x for x in n(t)if x not in r]
  p=f"Oh {d['name']}, {M[d['mood']]}!"
  if r:p+=' I remember '+', '.join(r)+'.'
  p+=' Always here for you.'
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':['met '+x for x in dict.fromkeys(n(m))]})+'\n')
