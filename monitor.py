
import csv,sys,urllib.request,urllib.robotparser
from html.parser import HTMLParser
class T(HTMLParser):
 def __init__(self): super().__init__(); self.rows=[]; self.cur=None; self.cell=None
 def handle_starttag(self,t,a):
  if t=='tr': self.cur=[]
  if t in ('td','th') and self.cur is not None: self.cell=''
 def handle_data(self,d):
  if self.cell is not None: self.cell+=d.strip()
 def handle_endtag(self,t):
  if t in ('td','th') and self.cell is not None: self.cur.append(self.cell); self.cell=None
  if t=='tr' and self.cur: self.rows.append(self.cur); self.cur=None
def main(url='https://example.com/',saida='dados.csv'):
 rp=urllib.robotparser.RobotFileParser(); rp.set_url(url.rstrip('/')+'/robots.txt')
 try: rp.read()
 except Exception: pass
 if not rp.can_fetch('*',url): raise SystemExit('robots.txt não permite')
 html=urllib.request.urlopen(url,timeout=20).read().decode('utf-8','ignore'); p=T(); p.feed(html)
 rows=p.rows or [['url','titulo_presente'],[url,str('<title>' in html.lower())]]
 with open(saida,'w',newline='',encoding='utf-8') as f: csv.writer(f).writerows(rows)
 print(len(rows),'linhas ->',saida)
if __name__=='__main__': main(*sys.argv[1:])
