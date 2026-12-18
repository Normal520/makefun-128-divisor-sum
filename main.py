import sys,os
from math import gcd
P=(2,3,5,7,11,13,17,19,23,29,31,37)
def prime(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in P:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def rho(n):
 c=1
 while 1:
  y=r=q=g=1;y=2
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g<2:
    ys=y
    for _ in range(min(128,r-k)):
     y=(y*y+c)%n;q=q*abs(x-y)%n
    g=gcd(q,n);k+=128
   r*=2
  if g==n:
   g=1
   while g<2:
    ys=(ys*ys+c)%n;g=gcd(abs(x-ys),n)
  if g<n:return g
  c+=1
def fac(n,f):
 for p in P:
  while n%p<1:n//=p;f[p]=f.get(p,0)+1
 if n<2:return
 if prime(n):f[n]=f.get(n,0)+1;return
 d=rho(n);fac(d,f);fac(n//d,f)
def solve(d):
 v=list(map(int,d.split()));c={};o=[]
 for x in v[1:v[0]+1] if v else[]:
  if x not in c:
   f={};fac(x,f);s=1
   for p,e in f.items():s*=(p**(e+1)-1)//(p-1)
   c[x]=s
  o.append(str(c[x]))
 return'\n'.join(o)+'\n' if o else''
fs=sorted(f for f in os.listdir('/input')if f.endswith('.in'))if os.path.isdir('/input')else[]
if fs:
 os.makedirs('/output',exist_ok=True)
 for f in fs:open('/output/'+f[:-3]+'.out','w').write(solve(open('/input/'+f).read()))
else:sys.stdout.write(solve(sys.stdin.read()))
