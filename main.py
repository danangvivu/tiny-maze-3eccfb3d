import glob;f=glob.glob('/input/*')[0];e=open(f).read().split()[::-1].pop;w=open('/output/'+f[7:-2]+'out','w').write
for _ in[0]*int(e()):
 r=int(e());c=int(e())+1;g='#'*c+'#'.join(e()for _ in[0]*r)+'#'*c;d={g.index('S'):0};q=[*d]
 for x in q:
  for n in x+1,x-1,x+c,x-c:
   if g[n]!='#'and n not in d:d[n]=d[x]+1;q+=[n]
 w(f'{d.get(g.index("E"),-1)}\n')