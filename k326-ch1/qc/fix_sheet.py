# Revision sheet: no text under 12 px, and page 2 fits its A4 page when printed (it ran 71 px past the footer).
import sys,re
s=open(sys.argv[1],encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s; c=s.count(old); assert c==cnt,(old[:60],c); s=s.replace(old,new)
rep('.bn-cr{position:absolute;right:10px;bottom:6px;z-index:1;font-size:10px;','.bn-cr{position:absolute;right:10px;bottom:6px;z-index:1;font-size:12px;')
rep('.bn-cr2{display:block;text-align:right;font-size:9.5px;','.bn-cr2{display:block;text-align:right;font-size:12px;')
rep('.fig small{display:block;font-size:9.5px;','.fig small{display:block;font-size:12px;')
rep('bottom:7mm;display:flex;justify-content:space-between;font-size:11px;','bottom:7mm;display:flex;justify-content:space-between;font-size:12px;')
# page 2: the prefix table in two halves side by side, so the page fits A4 without making anything smaller
i=s.find('<table><thead><tr><th>Prefix</th><th>Symbol</th><th>Factor</th></tr></thead><tbody>'); e=s.find('</tbody></table>',i)+len('</tbody></table>')
t=s[i:e]; rows=re.findall(r'<tr>.*?</tr>',t[t.find('<tbody>'):]); assert len(rows)==9
H='<thead><tr><th>Prefix</th><th>Symbol</th><th>Factor</th></tr></thead>'
new='<div class="tbl2"><table>'+H+'<tbody>'+''.join(rows[:5])+'</tbody></table><table>'+H+'<tbody>'+''.join(rows[5:])+'</tbody></table></div>'
s=s[:i]+new+s[e:]
rep('.figs{display:grid;','.tbl2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;align-items:start}.tbl2 table{margin:0}\n@media (max-width:560px){.tbl2{grid-template-columns:1fr}}\n.figs{display:grid;')
open(sys.argv[2],'w',encoding='utf-8').write(s); print('ok',len(s))
