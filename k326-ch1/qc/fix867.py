# QC round 2: the "Learn this sentence" frame for changing a prefix, in words (guide and sheet)
NB=' '
NEWF='(Milli) means (×'+NB+'10⁻³), so (867'+NB+'ms) is (867'+NB+'×'+NB+'10⁻³'+NB+'s), which is (0.867'+NB+'s).'
g=open('orig/K326 Ch1 Revision Guide.html',encoding='utf-8').read()
old='<p class="ft">(867 ms) = (867) × (10⁻³) (s) = (0.867 s).</p>'; assert g.count(old)==1
g=g.replace(old,'<p class="ft">'+NEWF+'</p>')
open('work/K326 Ch1 Revision Guide.html','w',encoding='utf-8').write(g)
s=open('work/K326 Ch1 Revision Sheet.html',encoding='utf-8').read()
old='<div class="key"><b>Learn this sentence.</b> (867 ms) = (867) × (10⁻³) (s) = (0.867 s).</div>'; assert s.count(old)==1, s.count(old)
s=s.replace(old,'<div class="key"><b>Learn this sentence. Change only the words in brackets.</b> '+NEWF+'</div>')
open('work/K326 Ch1 Revision Sheet.html','w',encoding='utf-8').write(s); print('ok')
