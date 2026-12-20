import os,re
g=os.getenv;i=g('MAKEFUN_INPUT_DIR','/input');f=os.listdir(i)[0]
open(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(i+'/'+f).read())))))