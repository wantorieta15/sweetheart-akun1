import json,os,re,sys
L='happy yay wonderful delighted celebrate glad sunshine sad sorry hug comfort gentle tissues heart tired rest nap cozy recharge cheer pillow anxious breathe steady safe calm slowly grounded angry vent unfair fuming rant frustrating steam excited thrilling buzzing woohoo eager ecstatic hype lonely company together friend beside alone visit bored game puzzle adventure explore riddle quest'.split()
M={L[i]:L[i+1]for i in range(0,56,7)}
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
def s(c):
 n,m,h,g=c['name'],c['mood'],c['history'],c['message']
 w={x.lower()for x in W(g)if len(x)>2}
 u=[t[6:]for t in h if t[:6]=='user: ']
 r=[]
 for t in u:
  if any(x.lower()in w for x in W(t)):
   r+=[y for y in N(t)if y not in r]
 e=[]
 for y in N(g):
  if y not in e:e.append(y)
 R=[]
 while e:
  b=e.pop(0)
  while e and len(b)+1+len(e[0])<101:b+=' '+e.pop(0)
  R.append(b)
 l=None
 for t in h[::-1]:
  if t[:11]=='companion: ':l=[x.lower()for x in W(t[11:])];break
 d=M[m]
 a=' and '.join(r)+' with you'if r else 'you'
 p=n+', '+d+', thinking of '+a+', always here for you'
 if l and[x.lower()for x in W(p)]==l:p+=' again'
 if len(p)>400:
  p=n+', '+d+' '+' '.join(r)
  if l and[x.lower()for x in W(p)]==l:p+=' again'
 return{'reply':p,'remember':R[:10]}
o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(o,exist_ok=True)
P=sys.argv[1:]
F=[x if x.endswith('.in')else '/input/'+x+'.in'for x in P]if P else['/input/'+f for f in sorted(os.listdir('/input'))if f.endswith('.in')]
for q in F:
 c=json.load(open(q,encoding='utf-8'))
 open(o+'/'+q.split('/')[-1][:-3]+'.out','w').write(json.dumps(s(c))+'\n')
