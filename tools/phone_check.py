#!/usr/bin/env python3
"""Opens every screen of the website on seven phone sizes and lists text that is cut off, buttons that are too small,
and battle or walking buttons that sit below the screen.

    python3 tools/phone_check.py     (about 2 minutes; pictures of every screen go to /tmp/ph_<width>_<screen>.png)

Small print of 8.4px on the HP bars is known and fine.
"""
import asyncio,re,sys,os,threading,http.server,json,collections
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bug_finder.py'),encoding='utf8').read();src=src[:src.rindex('async def main')]
ns={'__file__':os.path.abspath(__file__),'__name__':'x'}; sys.argv=['x']; exec(src,ns)
from playwright.async_api import async_playwright
AUD=r'''window.FOLD=t=>[...document.querySelectorAll('#bact button,#pad button')].filter(b=>b.offsetParent&&b.getBoundingClientRect().bottom>innerHeight+2).map(b=>t+': BELOW THE SCREEN '+b.textContent.trim().slice(0,20)+' '+Math.round(b.getBoundingClientRect().bottom-innerHeight));window.AUD=(tag)=>{const W=innerWidth,out=new Set(),H=innerHeight;if(document.documentElement.scrollWidth>W+1)out.add('page scrolls sideways '+document.documentElement.scrollWidth+'>'+W);
 const nm=e=>e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'?'.'+e.className.split(' ').slice(0,2).join('.'):'')+' "'+(e.textContent||'').trim().replace(/\s+/g,' ').slice(0,28)+'"';
 document.querySelectorAll('body *').forEach(e=>{if(!e.offsetParent&&getComputedStyle(e).position!=='fixed')return;const r=e.getBoundingClientRect(),c=getComputedStyle(e);if(r.width<1||r.height<1||c.visibility==='hidden'||c.opacity==='0')return;
  let sc=false,clip=null;for(let p=e.parentElement;p;p=p.parentElement){const q=getComputedStyle(p);if(/auto|scroll/.test(q.overflowX)&&p.scrollWidth>p.clientWidth+1){sc=true}if(!clip&&/hidden|clip/.test(q.overflowX))clip=p}
  const own=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()),btn=e.tagName==='BUTTON'||e.tagName==='INPUT';
  if((own||btn)&&!sc){if(r.right>W+1||r.left<-1)out.add('OFF '+nm(e)+' '+Math.round(r.left)+'-'+Math.round(r.right));else if(clip){const k=clip.getBoundingClientRect();if(r.right>k.right+2||r.left<k.left-2)out.add('CLIPPED '+nm(e)+' by '+nm(clip).split(' "')[0])}}
  if(own&&e.scrollWidth>e.clientWidth+2&&c.overflowX!=='visible'&&e.clientWidth>0)out.add('CUT '+nm(e));
  if(own&&parseFloat(c.fontSize)<8.5)out.add('TINY '+c.fontSize+' '+nm(e));
  if(btn&&(r.height<24||r.width<20)&&!e.disabled)out.add('SMALLBTN '+nm(e)+' '+Math.round(r.width)+'x'+Math.round(r.height));
  if(btn&&e.scrollWidth>e.clientWidth+2)out.add('BTNTEXT '+nm(e))});return [...out].map(x=>tag+': '+x)}'''
SCR=r'''async()=>{const o=[];const P={teamPanel:()=>teamPanel(false),bagPanel,dexPanel,mapPanel,questPanel,settingsPanel,cardPanel,achPanel,shopPanel:()=>shopPanel('cap'),storagePanel,daycarePanel,skywayPanel,chimePanel,tutor:()=>tutorPanel(4),sumInfo:()=>summary('p0'),sumStats:()=>summary('p0','stats'),sumMoves:()=>summary('p0','moves'),sumMemo:()=>summary('p0','memo'),teach:()=>teachPick(2,167),nick:()=>nickPanel(S.party[0]),starter:()=>starterPanel(),newGame:newGamePanel,intro:introPanel};
 o.push(...AUD('title'));
 TT.reset(18);S.party=[];[5,8,56,82,59,104].forEach((s,i)=>{const m=mk(s,85);initMoves(m);S.party.push(m)});TT.bag();for(let i=0;i<40;i++){const m=mk(i*2,30);initMoves(m);S.box.push(m)}S.money=1234567;S.map='fernbrook';[S.x,S.y]=devSpot('fernbrook');S.visited={town:1,fernbrook:1,marisport:1};status();window.__fix=1;
 o.push(...AUD('walking'),...FOLD('walking'));if(window.SHOT)await SHOT('walk');
 for(const k in P){try{P[k]()}catch(e){o.push(k+': ERR '+e.message);continue}await __sleep(120);o.push(...AUD(k));if(window.SHOT)await window.SHOT(k);closePanel()}
 return o}'''
BAT=r'''async()=>{const o=[];TT.reset(18);S.party=[];[5,8].forEach(s=>{const m=mk(s,85);initMoves(m);S.party.push(m)});TT.bag();S.map='meadow' in WORLD?'meadow':Object.values(WORLD).find(m=>m.enc).id;[S.x,S.y]=devSpot(S.map);startBattle({npc:{trainer:1,name:'Test Trainer',id:'tt',flag:'tt',team:()=>[[102,80],[3,10]],win:'ok'}});
 for(let i=0;i<4000&&!(B&&!B.busy&&bact.querySelector('[data-a=fight]'));i++){if(msgDone)msgDone();await __sleep(2)}o.push(...AUD('battle menu'),...FOLD('battle menu'));if(window.SHOT)await SHOT('battle');bact.querySelector('[data-a=fight]').click();await __sleep(60);o.push(...AUD('battle moves'),...FOLD('battle moves'));if(window.SHOT)await SHOT('moves');
 const pr=chooseForget(S.party[0],195);await __sleep(100);o.push(...AUD('forget move'));if(window.SHOT)await SHOT('forget');return o}'''
async def main():
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),ns['Quiet']);threading.Thread(target=srv.serve_forever,daemon=True).start()
    agg=collections.OrderedDict()
    async with async_playwright() as pw:
        b=await pw.chromium.launch()
        for w,h in [(320,568),(375,667),(360,740),(390,844),(568,320),(667,375),(780,360)]:
            c=await b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,device_scale_factor=2);pg=await c.new_page()
            async def route(r):
                if '127.0.0.1' in r.request.url: await r.continue_()
                else: await r.abort()
            await pg.route('**/*',route); await pg.add_init_script('('+ns['SETUP']+')(5)')
            async def shot(k,w=w,h=h):
                await pg.screenshot(path=f'/tmp/ph_{w}_{k}.png')
            await pg.expose_function('SHOT',shot)
            await pg.goto(f'http://127.0.0.1:{srv.server_port}/?debug',wait_until='domcontentloaded');await pg.wait_for_function('window.__gale');await pg.wait_for_timeout(900)
            await pg.evaluate(AUD);await pg.evaluate('g=>window.__gale.ev(g)',ns['GAME'])
            for J in (SCR,BAT):
                try: r=await asyncio.wait_for(pg.evaluate("j=>window.__gale.ev('('+j+')()')",J),90)
                except Exception as e: r=['FAIL '+str(e)[:300]]
                for x in r: agg.setdefault(x,[]).append(f'{w}x{h}')
            await c.close()
        await b.close()
    for x,v in list(agg.items())[:int(sys.argv[1]) if len(sys.argv)>1 else 120]: print(' '.join(v),'|',x)
    print(len(agg))
asyncio.run(main())
