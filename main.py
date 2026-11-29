import json,math,os
from statistics import median as m
def f(t,v):
 y=[math.log10(x) for x in v];s=sorted(y);c=None;g=0
 for i in range(len(y)-1):
  d=s[i+1]-s[i]
  if c is None and d>=.35:c=s[i+1]
  if d>g:g=d;e=s[i+1]
 if c is None and g>=.15:c=e
 a=[(p,q) for p,q in zip(t,y) if c is None or q>=c]
 T,Y=map(list,zip(*a));n=len(Y)
 if n<15 or T[-1]-T[0]<14:return 'insufficient_data',None
 S=[m(Y[max(0,i-1):i+2]) for i in range(n)]
 def C(i):
  L0=m(Y[max(0,i-10):i]);L1=m(Y[-10:]);P=max(S[i:])
  if P-L0>.15 and (P-L1)/(P-L0)>.5:return 'spike_recovery'
  d=(T[i]+T[-1])/2;k=i
  while k<n and T[k]<d:k+=1
  return 'sustained_rise' if m(Y[k:])-m(Y[i:k])>.08 else 'step_stable'
 b=None
 for i in range(1,n):
  r=(S[i]-S[i-1])/max(T[i]-T[i-1],.5)
  if r>=.06 and m(Y[i:i+10])-m(Y[max(0,i-10):i])>=.05 and i>=6 and n-i>=7 and T[i-1]-T[0]>=10 and T[-1]-T[i]>=14 and (b is None or r>b[0]):b=(r,i)
 if b:return C(b[1]),T[b[1]]
 b0=m(Y[:7]);b1=m(Y[-7:]);p=max(S);L=h=0;q=(T[0]+T[-1])/2;k=0
 while T[k]<q:k+=1
 if b1-b0>.06 and m(Y[k:])-m(Y[:k])>.06:h=b0+.2*(b1-b0)
 if p-b0>.2 and (p-b1)/(p-b0)>.5:L='spike_recovery';h=b0+.2*(p-b0)
 if h:
  j=next((i for i in range(n) if S[i]>=h and m(S[i:i+5])>=h),None)
  if j is not None and j>=6 and n-j>=7 and T[j-1]-T[0]>=10 and T[-1]-T[j]>=14:return L or C(j),T[j]
 B=m(Y[:max(6,n//2)]);L=0
 while L<n and Y[~L]>B+.12:L+=1
 if 2<=L<=5 and 2*T[-1]-T[~L]-T[n-L]<14 and m(Y[n-L:])>B+.15:return 'insufficient_data',None
 return 'no_change',None
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for x in sorted(os.listdir(I)):
 if x[-3:]=='.in':
  d=json.load(open(f'{I}/{x}'));l,o=f(d['timestamps'],d['values'])
  open(f'{O}/{x[:-2]}out','w').write('{"label":"%s","onset_time":%s}\n'%(l,o or 'null'))
