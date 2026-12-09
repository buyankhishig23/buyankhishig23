from hub_data import*
from hub_data import escape,math
def render(d):
	W,P,BH=1200,24,150;H=P+96+20+200+20+BH+P;o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">','<style>text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}.l{font-size:12px;fill:%s;letter-spacing:1px}.v{font-size:30px;font-weight:700;fill:%s}.h{font-size:17px;font-weight:600;fill:%s}.s{font-size:13px;fill:%s}</style>'%(MUTED,TXT,TXT,MUTED),f'<rect width="{W}" height="{H}" rx="14" fill="{BG}"/>']
	def card(x,y,w,h):o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{CARD}" stroke="{LINE}"/>')
	tiles=[('TOTAL REPOS',d['repos']),('ALL STARS',d['stars']),('FOLLOWERS',d['followers']),('YEARS ACTIVE',d['years'])];tw=(W-2*P-48)/4
	for(i,(lab,val))in enumerate(tiles):x=P+i*(tw+16);card(x,P,tw,96);o.append(f'<text x="{x+tw/2}" y="{P+52}" text-anchor="middle" class="v">{fmt(val)}</text>');o.append(f'<text x="{x+tw/2}" y="{P+78}" text-anchor="middle" class="l">{lab}</text>')
	y0=P+96+20;card(P,y0,W-2*P,200);o.append(f'<text x="{P+20}" y="{y0+32}" class="h">Contributions</text>');o.append(f'<text x="{W-P-20}" y="{y0+32}" text-anchor="end" class="s">contributions in the last year</text>');o.append(f'<text x="{W-P-222}" y="{y0+32}" text-anchor="end" font-size="15" font-weight="700" fill="{TXT}">{d["total"]}</text>');weeks=d['weeks'][-53:];mx=max([c for w in weeks for c in w]+[1]);cell,gap=15,5;gx=P+(W-2*P-len(weeks)*(cell+gap))/2
	for(wi,w)in enumerate(weeks):
		for(di,c)in enumerate(w):lvl=0 if c==0 else min(4,1+int(3*c/mx));o.append(f'<rect x="{gx+wi*(cell+gap):.1f}" y="{y0+50+di*(cell+gap)}" width="{cell}" height="{cell}" rx="3" fill="{GREENS[lvl]}"/>')
	y1=y0+200+20;lw=700;card(P,y1,lw,BH);o.append(f'<text x="{P+20}" y="{y1+32}" class="h">Tech Stack</text>');o.append(f'<text x="{P+20}" y="{y1+62}" class="l">CORE TECHNOLOGIES</text>');cx,cy=P+20,y1+80
	for t in STACK:
		cw=26+8.2*len(t)
		if cx+cw>P+lw-20:cx,cy=P+20,cy+42
		col=LANG_COLORS.get(t,GOLD);o.append(f'<rect x="{cx}" y="{cy}" width="{cw:.0f}" height="30" rx="15" fill="{BG}" stroke="{LINE}"/>');o.append(f'<circle cx="{cx+14}" cy="{cy+15}" r="4" fill="{col}"/>');o.append(f'<text x="{cx+24}" y="{cy+20}" font-size="13" fill="{TXT}">{escape(t)}</text>');cx+=cw+10
	rx0=P+lw+16;rw=W-P-rx0;card(rx0,y1,rw,BH);langs=sorted(d['langs'].items(),key=lambda kv:-kv[1])[:5];tot=sum(v for(_,v)in langs)or 1;ccx,ccy,r=rx0+85,y1+BH/2,50;circ=2*math.pi*r;o.append(f'<circle cx="{ccx}" cy="{ccy}" r="{r}" fill="none" stroke="{LINE}" stroke-width="14"/>');off=0
	for(i,(name,v))in enumerate(langs):col=LANG_COLORS.get(name,FALLBACK[i%len(FALLBACK)]);seg=circ*v/tot;o.append(f'<circle cx="{ccx}" cy="{ccy}" r="{r}" fill="none" stroke="{col}" stroke-width="14" stroke-dasharray="{seg:.2f} {circ:.2f}" stroke-dashoffset="{-off:.2f}" transform="rotate(-90 {ccx} {ccy})"/>');off+=seg;ly=y1+30+i*24;o.append(f'<circle cx="{rx0+180}" cy="{ly-4}" r="5" fill="{col}"/>');o.append(f'<text x="{rx0+194}" y="{ly}" font-size="14" fill="{TXT}">{escape(name)}</text>');o.append(f'<text x="{rx0+rw-20}" y="{ly}" text-anchor="end" class="s">{100*v/tot:.0f}%</text>')
	o.append(f'<text x="{ccx}" y="{ccy+5}" text-anchor="middle" class="s">{len(langs)} langs</text>');o.append('</svg>');return'\n'.join(o)
if __name__=='__main__':data=json.load(open(os.environ['MOCK']))if os.environ.get('MOCK')else fetch();os.makedirs(os.path.dirname(OUT)or'.',exist_ok=True);open(OUT,'w').write(render(data));print('wrote',OUT)
