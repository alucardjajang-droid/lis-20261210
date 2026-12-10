import os
from bisect import*
I=os.getenv('MAKEFUN_INPUT_DIR')or'/input';O=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output'
i=os.listdir(I)[0]
d=[*map(int,open(I+'/'+i).read().split())]
p=1;r=''
while p<len(d):
 n=d[p];p+=1;s=[]
 for x in d[p:p+n]:
  j=bisect_left(s,x);s[j:j+1]=[x]
 p+=n;r+=f'{len(s)}\n'
open(O+'/'+i[:-2]+'out','w').write(r)
