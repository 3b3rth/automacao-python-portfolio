
import glob,sys
from openpyxl import Workbook,load_workbook
def main(padrao='filial_*.xlsx',saida='relatorio_mensal.xlsx'):
 wb=Workbook(); ws=wb.active; ws.title='Resumo'; ws.append(['arquivo','linhas','total_valor']); det=wb.create_sheet('Detalhes'); first=True; tot=0
 for p in sorted(glob.glob(padrao)):
  s=load_workbook(p,data_only=True).active; rows=list(s.iter_rows(values_only=True)); head=rows[0]; vi=head.index('valor'); vals=[r[vi] for r in rows[1:] if isinstance(r[vi],(int,float))]
  ws.append([p,len(rows)-1,sum(vals)]); tot+=sum(vals)
  if first: det.append(['arquivo',*head]); first=False
  for r in rows[1:]: det.append([p,*r])
 ws.append(['TOTAL','',tot]); wb.save(saida); print(saida,tot)
if __name__=='__main__': main(*sys.argv[1:])
