from bisect import*;from glob import*
f,=glob('/input/*')
a=map(int,open(f).read().split());n=next
for _ in[0]*n(a):
 d=[]
 for _ in[0]*n(a):j=bisect(d,x:=n(a));d[j:j+1]=x+1,
 print(len(d),file=open(f'/output/{f[7:-2]}out','a'))