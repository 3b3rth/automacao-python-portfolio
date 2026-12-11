
import csv,sys
from collections import Counter
def load(p):
 rows=list(csv.DictReader(open(p,encoding='utf-8-sig')))
 return Counter((r['data'],r['descricao'].strip().lower(),float(r['valor'])) for r in rows)
def main(a='extrato.csv',c='controle.csv',o='divergencias.csv'):
 A,C=load(a),load(c); out=[]
 for k in sorted(set(A)|set(C)):
  if A[k]!=C[k]: out.append([*k,A[k],C[k],'só extrato' if C[k]==0 else 'só controle' if A[k]==0 else 'quantidade difere'])
 with open(o,'w',newline='',encoding='utf-8') as f:
  x=csv.writer(f); x.writerow(['data','descricao','valor','qtd_extrato','qtd_controle','tipo']); x.writerows(out)
 print(f'{len(out)} divergências -> {o}')
if __name__=='__main__': main(*sys.argv[1:])
