#!/usr/bin/env python3
"""Galewild bug finder for the website.

    python3 tools/bug_finder.py            everything (about 3 minutes)
    python3 tools/bug_finder.py battles    just one part: data, maps, panels, story, battles, walk, signin
    python3 tools/bug_finder.py --seed 7   replay a run (every run prints its seed)

It opens the real index.html in a hidden browser with the internet blocked (nobody's saves are touched), speeds the
game's clock up, and then checks all the data and maps, clicks through every menu, and plays random battles and walks
around at random. After every step it looks for things that should never happen: errors, HP below zero, a fainted
Wildkin still fighting, a screen that stops responding...
'signin' opens the site with a pretend cloud and slow pictures or a slow cloud, for a new player and for old saves.
Needs: pip install playwright && playwright install chromium
"""
import asyncio, collections, http.server, os, random, sys, threading
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
PARTS = ['data', 'maps', 'panels', 'story', 'battles', 'walk', 'signin']
args = [a for a in sys.argv[1:] if a in PARTS] or PARTS
SEED = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else random.randrange(1, 10**6)
WORKERS = 2

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

# runs before the game: faster clock, repeatable luck, errors collected
SETUP = '''(seed)=>{
 let a=seed>>>0;Math.random=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
 const X=60,st=window.setTimeout.bind(window),pn=performance.now.bind(performance),raf=window.requestAnimationFrame.bind(window);
 window.__sleep=ms=>new Promise(r=>st(r,ms));
 window.setTimeout=(f,ms,...r)=>st(f,(ms||0)/X,...r);performance.now=()=>pn()*X;window.requestAnimationFrame=f=>raf(()=>f(pn()*X));
 window.__bugs=[];const cnt={};const add=(k,m)=>{cnt[k]=(cnt[k]||0)+1;window.__bugs.push(k+': '+String(m).slice(0,400)+(window.__trail&&cnt[k]<40?' {'+window.__trail()+'}':''))};window.__bug=add;
 addEventListener('error',e=>e.message?add('error',e.message+' @'+(e.lineno||'')+' '+((e.error&&e.error.stack||'').split('\\n').slice(1,4).map(s=>s.trim().split(' ')[1]).join(' < '))):add('missing file',(e.target&&(e.target.src||e.target.href))||'?'),true);
 addEventListener('unhandledrejection',e=>add('error (async)',(e.reason&&e.reason.message||e.reason)+' '+((e.reason&&e.reason.stack||'').split('\\n').slice(1,5).map(s=>s.trim().split(' ')[1]).join(' < '))));
}'''

# helpers inside the game's own scope
GAME = r'''
window.TT=(()=>{
 const R=Math.random,pick=a=>a[Math.floor(R()*a.length)],bug=window.__bug,sleep=window.__sleep;
 const ALLF=[...new Set(DEVSTEPS.flatMap(d=>d[1]))];
 function reset(step){ // a clean game, as far into the story as `step`
  try{closePanel()}catch(e){}
  B=null;S=fresh();S.name='Tester';S.gender=pick(['m','f','n']);S.started=true;S.starter=pick([3,6,9]);S.intro=1;
  const keep=new Set(DEVSTEPS.slice(0,(step??DEVSTEPS.length-1)+1).flatMap(d=>d[1]));keep.forEach(f=>S.flags[f]=1);
  $('title')&&($('title').style.display='none');hideTitle();mode='walk';hideMsg();status();updMove()}
 function team(n,lv){S.party=[];for(let i=0;i<n;i++){const m=mk(Math.floor(R()*SP.length),Math.max(1,Math.min(100,lv+Math.floor(R()*9)-4)),R()<.1);initMoves(m);if(R()<.3)m.item=pick(['mend','clear','pband','mband','feather']);S.party.push(m)}}
 function bag(){Object.keys(ITEMS).forEach(k=>{if(!ITEMS[k].key)S.items[k]=1+Math.floor(R()*4)})}
 // things that must always be true
 function rules(where){
  const bad=t=>bug('rule',t+' ['+where+']');
  if(!Number.isFinite(S.money)||S.money<0||S.money%1)bad('money is '+S.money);
  for(const k in S.items)if(!(S.items[k]>=0)||S.items[k]%1)bad('item count '+k+' = '+S.items[k]);
  if(S.party.length>6)bad('team of '+S.party.length);
  const ids=new Set();
  for(const m of[...S.party,...S.box,...(B?[B.foe,B.foe2,B.ally].filter(Boolean):[])]){if(m.egg)continue;const s=stats(m),n=SP[m.sid]?SP[m.sid].name:'missing #'+m.sid;
   if(!Number.isFinite(m.hp)||m.hp<0||m.hp>s.hp||m.hp%1)bad(n+' hp '+m.hp+'/'+s.hp);
   if(!(m.lvl>=1&&m.lvl<=100))bad(n+' level '+m.lvl);if(!Number.isFinite(m.xp)||m.xp<0)bad(n+' xp '+m.xp);
   if(m.mv){if(m.mv.length>4||!m.mv.length)bad(n+' has '+m.mv.length+' moves');if(new Set(m.mv).size<m.mv.length)bad(n+' knows a move twice');m.mv.forEach((id,i)=>{if(!MOVES[id])bad(n+' missing move '+id);else if(!(m.pp[i]>=0&&m.pp[i]<=MOVES[id].pp))bad(n+' pp '+m.pp[i]+'/'+MOVES[id].pp)})}
   if(ids.has(m.uid)&&m.uid!=null&&!(B&&m===B.foe))bad('two Wildkin share an id');ids.add(m.uid)}
  const t=document.getElementById('scr').innerText+pn.innerText;const w=/\b(undefined|NaN|\[object Object\]|null)\b/.exec(t);if(w)bad('screen shows "'+w[0]+'": '+t.slice(Math.max(0,w.index-50),w.index+30).replace(/\s+/g,' '))}
 const trail=[];let lastMsg='';const note=t=>{trail.push(t);if(trail.length>14)trail.shift()};
 const tick=()=>{const t=msg.textContent;if(t!==lastMsg){lastMsg=t;note('"'+t.slice(0,60)+'"')}};window.__trail=()=>trail.join(' > ');
 const vis=b=>!b.disabled&&b.offsetParent!==null;
 const SKIP=/goog|mail|out|push|keep|ngy|acct|acin|ld|cp/;
 const btns=()=>{const p=pn.style.display==='block'?[...pn.querySelectorAll('button')].filter(vis).filter(b=>!Object.keys(b.dataset).some(k=>/^(goog|mail|out|push|keep|ngy|acct|acin|ld|cp|ng)$/.test(k))):[];return p.length?p:[...bact.querySelectorAll('button')].filter(vis)};
 const state=()=>[mode,S.map,S.x,S.y,msg.textContent,pn.innerHTML.length,bact.innerHTML.length,B&&B.foe&&B.foe.hp,B&&B.me&&B.me.hp].join('|');
 // play whatever battle is on with random taps until it ends
 async function fight(where,opt={}){
  let last='',still=0;
  for(let t=0;t<4000&&(B||mode==='battle');t++){
   tick();if(msgDone)msgDone();
   const b=btns();
   if(B&&!B.busy&&b.length){
    if(B.me.hp<=0&&bact.querySelector('[data-a=fight]')&&!bact.querySelector('[data-sw]')){bug('rule','fainted '+SP[B.me.sid].name+' is asked to fight ['+where+']');}
    if(!opt.win||R()<.7){const c=pick(b);if(!(opt.noRun&&c.dataset.a==='run')){note('tap '+c.textContent.slice(0,18));c.click()}}else{const f=bact.querySelector('[data-a=fight]')||bact.querySelector('[data-m]')||pick(b);note('tap '+f.textContent.slice(0,18));f.click()}
   }else if(b.length&&pn.style.display==='block'){const c=pick(b);note('tap '+c.textContent.slice(0,18));c.click()}
   if(pn.style.display==='block'){const i=pn.querySelector('input');if(i&&R()<.3)i.value='Zed'}
   await sleep(1);rules(where);
   const s=state();if(s===last){if(++still>1500){bug('stuck','battle stopped responding ['+where+'] '+s.slice(0,160)+' busy='+(B&&B.busy)+' buttons='+b.length);B=null;mode='walk';break}}else{still=0;last=s}}
  if(B){bug('stuck','battle never ended ['+where+']');endBattle()}
  for(let i=0;i<600&&(mode!=='walk'||evoBusy||EVQ.length);i++){if(msgDone)msgDone();const b=btns();if(b.length&&R()<.5)pick(b).click();if(mode==='ending'&&i>60){closePanel();mode='walk'}await sleep(1)}
  if(mode!=='walk'){bug('stuck','after the battle the game stayed in "'+mode+'" ['+where+']');mode='walk'}
  try{closePanel()}catch(e){}rules(where+' (after)')}
 return{R,pick,reset,team,bag,rules,fight,sleep,btns,state,ALLF}})();
'''

JS = {
'data': r'''async()=>{const bug=window.__bug,bad=(t)=>bug('data',t);
 DEVDATA().forEach(bad);DEVSPR().filter(t=>!/^#99 Overclox back.*edge/.test(t)).forEach(t=>bug('art',t)); // (Overclox's gear only just touches the top: looked at, fine)
 const T=TYPES;MOVES.forEach((m,i)=>{if(!m)return;if(!m.n||!T.includes(m.t)||!(m.pp>0)||!'psx'.includes(m.c)||!(m.a>0))bad('move '+i+' '+JSON.stringify(m));if(m.c==='x'&&!m.e)bad('status move '+m.n+' does nothing');if(m.c!=='x'&&!(m.p>0))bad('attack '+m.n+' has no power');if(!effText(m)&&m.e&&!m.e.heal)bad('move '+m.n+' has no effect text')});
 const names={};SP.forEach(s=>{if(names[s.name])bad('two Wildkin named '+s.name);names[s.name]=1;if(!abInfo(s.id)||!abInfo(s.id)[1])bad(s.name+' has no ability text');for(const lv of[1,5,20,50,100]){const m=mk(s.id,lv);initMoves(m);if(!m.mv.some(k=>MOVES[k].c!=='x'))bad(s.name+' Lv '+lv+' has no attacking move')}
  if(s.next!=null&&!s.evl&&!s.evs)bad(s.name+' can never evolve into '+SP[s.next].name);if(s.evs&&!ITEMS[s.evs])bad(s.name+' needs missing item '+s.evs)});
 // can every Wildkin be found somehow?
 const got=new Set();for(const k in SPAWN)SPAWN[k].forEach(e=>got.add(e[0]));for(const k in NIGHTADD)NIGHTADD[k].forEach(e=>got.add(e[0]));[3,6,9,76,77,51].forEach(i=>got.add(i));Object.keys(LGWHERE).forEach(i=>got.add(+i));let n=0;while(n!==got.size){n=got.size;SP.forEach(s=>{if(got.has(s.id)&&s.next!=null)got.add(s.next)})}
 SP.forEach(s=>{if(!got.has(s.id))bad(s.name+' (#'+(s.id+1)+') cannot be found or evolved into')});
 for(const k in ITEMS){const i=ITEMS[k];if(!i.n||!i.d)bad('item '+k+' has no name or text');if(IIMG.has(k)||i.cap){const r=await fetch('sprites/'+(i.cap?'capsules':'items')+'/'+k+'.png');if(!r.ok)bad('no picture for '+i.n)}if(i.p>0&&sellV(k)>=i.p)bad(i.n+' sells for as much as it costs')}
 CITY_ORDER.forEach((c,i)=>{if(WORLD[c+'_house3']&&!TUT[i])bad('the Move Tutor in '+c+' has nothing to teach')});TUT.flat().forEach(id=>{if(!MOVES[id])bad('a Move Tutor teaches missing move '+id)});
 LEAGUE.forEach(L=>L.team.forEach(([s,l])=>{if(!SP[s])bad(L.name+' has missing Wildkin '+s)}))}''',
'maps': r'''async()=>{const bug=window.__bug;TT.reset();DEVSCAN().forEach(t=>bug('map',t));
 // both ends of every door and trail
 for(const m of Object.values(WORLD))for(const[k,w]of Object.entries(m.warps)){const t=WORLD[w.to];if(!t)continue;if(w.x==null||w.y==null||w.x<0||w.y<0||w.x>=t.w||w.y>=t.h){bug('map',m.id+' '+k+' leads outside '+w.to);continue}if(SOLID.includes(gc(t,w.x,w.y)))bug('map',m.id+' '+k+' puts you inside a wall in '+w.to+' at '+w.x+','+w.y)}
 for(const m of Object.values(WORLD)){const at={};for(const e of m.ents)if(!e.show){const k=e.x+','+e.y;if(at[k])bug('map',m.id+': '+e.id+' and '+at[k]+' stand on the same spot');at[k]=e.id}
  TT.reset();TT.team(2,30);S.map=m.id;[S.x,S.y]=devSpot(m.id);try{await onEnter();render(performance.now())}catch(e){bug('map',m.id+' fails to draw: '+e.message)}await TT.sleep(12);mode='walk'}}''',
'panels': r'''async()=>{const bug=window.__bug,P={teamPanel:()=>teamPanel(false),bagPanel,dexPanel,mapPanel,questPanel,settingsPanel,cardPanel,achPanel,progPanel,shopPanel:()=>shopPanel('cap'),storagePanel,daycarePanel,skywayPanel,chimePanel,tutor:()=>tutorPanel(0),summary:()=>summary('p0')};
 for(const step of[1,5,12,18])for(const map of['fernbrook','voltara'])for(const name in P){TT.reset(step);TT.team(1+Math.floor(Math.random()*6),20+step*3);TT.bag();for(let i=0;i<40;i++){const m=mk(Math.floor(Math.random()*SP.length),30);initMoves(m);S.box.push(m)}S.money=50000;S.map=map;[S.x,S.y]=devSpot(map);S.visited={town:1,fernbrook:1,marisport:1};
  const w='menu '+name+', story '+step;try{P[name]()}catch(e){bug('error',w+': '+e.message+' '+(e.stack||'').split('\n')[1]);continue}
  for(let i=0;i<60;i++){TT.rules(w);if(pn.style.display!=='block'){if(mode!=='walk'||B)break;try{P[name]()}catch(e){break}}const b=TT.btns();if(!b.length)break;const c=TT.pick(b);window.__last=w+' > '+(c.textContent||'').trim().slice(0,30);const n=window.__bugs.length;c.click();if(msgDone)msgDone();await TT.sleep(1);for(let q=n;q<window.__bugs.length;q++)if(window.__bugs[q].startsWith('error')&&!window.__bugs[q].includes('['))window.__bugs[q]+=' ['+window.__last+']'}
  for(let i=0;i<1500&&(evoBusy||EVQ.length||mode!=='walk');i++){if(msgDone)msgDone();const b=TT.btns();if(b.length)TT.pick(b).click();await TT.sleep(1)}closePanel();if(mode!=='walk'){bug('stuck','left in "'+mode+'" after '+w);mode='walk'}B=null}}''',
# talk to every person at the moment in the story they show up
'story': r'''async()=>{const bug=window.__bug,fought=new Set(),half=__PART__;let talks=0;for(let step=0;step<DEVSTEPS.length;step++){for(const[mi,m]of Object.values(WORLD).entries()){if(mi%4!==half)continue;TT.reset(step);S.map=m.id;const list=m.ents.filter(e=>!e.deco&&(!e.show||e.show()));for(const e of list){const key=m.id+e.id;if(e.trainer?fought.has(key):step%3&&step!==18)continue;if(e.trainer)fought.add(key);talks++;TT.reset(step);TT.team(6,95);S.party.forEach(p=>{p.lvl=100;p.hp=stats(p).hp});TT.bag();S.map=m.id;S.x=e.x;S.y=Math.min(m.h-1,e.y+1);const w=m.id+' > '+e.id+' (story '+step+')';if(e.show&&!e.show())continue;
   const n=window.__bugs.length;try{interact(e)}catch(x){bug('error',w+': '+x.message);continue}
   let q=0,last='';for(let i=0;i<1500;i++){if(msgDone)msgDone();if(B)await TT.fight(w,{win:1,noRun:1});const b=TT.btns();if(b.length&&Math.random()<.4)TT.pick(b).click();await TT.sleep(0);const s=TT.state();q=s===last?q+1:0;last=s;if(mode==='walk'&&!B&&q>6)break;if(mode==='ending'&&q>30){closePanel();mode='walk'}if(q>500){bug('stuck','"'+mode+'" after talking to '+w+': '+msg.textContent.slice(0,80));break}}
   for(let k=n;k<window.__bugs.length;k++)if(window.__bugs[k].startsWith('error'))window.__bugs[k]+=' ['+w+']';B=null;mode='walk';closePanel();hideMsg();TT.rules(w)}}
  window.__done=step}return talks+' talks, '+fought.size+' trainers fought'}''',
'battles': r'''async()=>{const bug=window.__bug,R=Math.random,maps=Object.values(WORLD).filter(m=>m.enc).map(m=>m.id),t0=Date.now();let n=0;
 while(Date.now()-t0<__MS__){n++;const kind=TT.pick(['wild','wild','trainer','double','legend']);TT.reset(kind==='legend'?18:TT.pick([6,12,18]));const lv=TT.pick([5,20,50,90]);TT.team(1+Math.floor(R()*6),lv);TT.bag();S.money=5000;S.map=TT.pick(maps);[S.x,S.y]=devSpot(S.map);window.DEVWX=TT.pick([null,'','rain','sun','sand','snow']);if(R()<.3)S.party[Math.floor(R()*S.party.length)].hp=1;if(R()<.2)S.party[0].st=TT.pick(['slp','frz','par','brn','psn']);if(S.party[0].st==='slp')S.party[0].slp=2;
  const foes=()=>Array.from({length:1+Math.floor(R()*4)},()=>[Math.floor(R()*SP.length),lv]);const team=foes();const w='#'+n+' '+kind+' '+S.party.map(m=>SP[m.sid].name+m.lvl).join(',')+' vs '+(kind==='wild'?S.map:team.map(x=>SP[x[0]].name).join(','));
  try{if(kind==='trainer')startBattle({npc:{trainer:1,name:'Test Trainer',id:'tt',flag:'tt',team:()=>team,win:'Test Trainer: ok.'}});else if(kind==='legend')startBattle({legend:1,sid:TT.pick([76,77,102,103,104,105,106,107,51]),lv:50,flag:'vaelstrix',ev:R()<.5});else if(kind==='double')startDouble({name:'Test Duo',id:'td',flag:'td',foes:[...team,...foes()],ally:{name:'Juno',sid:6,lv},win:'Test Duo: ok.'});else{window.DEVWILD=[Math.floor(R()*SP.length),lv];startBattle()}}catch(e){bug('error',w+': '+e.message);B=null;continue}
  const k=window.__bugs.length;await TT.fight(w);for(let i=k;i<window.__bugs.length;i++)if(window.__bugs[i].startsWith('error'))window.__bugs[i]+=' ['+w+']'}window.DEVWX=null;return n+' battles'}''',
'walk': r'''async()=>{const bug=window.__bug,R=Math.random,t0=Date.now(),D=[[0,-1],[1,0],[0,1],[-1,0]];let steps=0,runs=0;const seen=new Set();
 while(Date.now()-t0<__MS__){runs++;const step=Math.floor(R()*DEVSTEPS.length);TT.reset(step);TT.team(3,60);TT.bag();S.map=TT.pick(Object.keys(WORLD));[S.x,S.y]=devSpot(S.map);onEnter();let d=TT.pick(D),stuck=0,trail=[];
  for(let i=0;i<350;i++){if(R()<.25)d=TT.pick(D);const w='walking in '+S.map+' '+S.x+','+S.y+' (story '+step+')';seen.add(S.map);if(mode==='walk'&&!B&&pn.style.display!=='block'){tryMove(d);steps++}
   if(B)await TT.fight(w);if(msgDone)msgDone();if(pn.style.display==='block'){const b=TT.btns();if(b.length)TT.pick(b).click()}await TT.sleep(3);const m=M();
   if(!WORLD[S.map]||S.x<0||S.y<0||S.x>=m.w||S.y>=m.h){bug('map','walked off the map: '+w);break}
   if(SOLID.includes(gc(m,S.x,S.y))&&!(gc(m,S.x,S.y)==='w'&&canSurf())&&!m.warps[S.x+','+S.y])bug('map','standing inside a wall: '+S.map+' '+S.x+','+S.y);
   if(mode!=='walk'&&mode!=='battle'){if(++stuck>900){bug('stuck','"'+mode+'" '+w+' '+msg.textContent.slice(0,60));mode='walk';break}}else stuck=0;}
  for(let i=0;i<400&&mode!=='walk';i++){if(msgDone)msgDone();if(B)await TT.fight('end of walk');const b=TT.btns();if(b.length)TT.pick(b).click();if(mode==='ending')mode='walk';await TT.sleep(1)}B=null;mode='walk';closePanel();TT.rules('walk')}return steps+' steps in '+seen.size+' places'}''',
}

async def one(pw, port, part, seed, i, found, notes):
    b = await pw.chromium.launch(args=['--mute-audio'])
    pg = await b.new_page(viewport={'width': 900, 'height': 700})
    async def net(r):
        u = r.request.url
        await (r.continue_() if u.startswith(f'http://127.0.0.1:{port}/') else r.abort())
    await pg.route('**/*', net)
    pg.on('response', lambda r: found.append(f'missing file: {r.url.split("/", 3)[3]} ({r.status})') if r.status >= 400 and 'favicon' not in r.url else None)
    await pg.add_init_script(f'({SETUP})({seed})')
    await pg.goto(f'http://127.0.0.1:{port}/?debug', wait_until='domcontentloaded')
    await pg.wait_for_function('window.__gale', timeout=20000); await pg.wait_for_timeout(500)
    await pg.evaluate('c=>{window.__gale.ev(c)}', GAME)
    if part == 'panels':  # can every button on the walking screen really be pressed? (not covered, not see-through to touches)
        dead = await pg.evaluate("""()=>{const g=window.__gale;g.ev('TT.reset();TT.team(3,20);S.map="town";S.x=11;S.y=9;onEnter();status();updMove()');
          return [...document.querySelectorAll('#scr button,#pad button,.pad button')].filter(b=>b.offsetParent&&!b.closest('#pn')&&getComputedStyle(b).opacity!=='0').filter(b=>{b.scrollIntoView({block:'nearest'});const r=b.getBoundingClientRect(),e=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return !(e&&(e===b||b.contains(e)))}).map(b=>b.id||b.textContent)}""")
        found += [f"button: {x} can't be pressed" for x in dead]
    code = JS[part].replace('__MS__', str({'battles': 75000, 'walk': 60000}.get(part, 0))).replace('__PART__', str(i))
    try:
        r = await asyncio.wait_for(pg.evaluate('c=>window.__gale.ev("("+c+")")()', code), 420)
        if r: notes.append(f'{part}: {r}')
    except Exception as e:
        found.append(f'crash: the {part} check stopped: {str(e)[:300]} (story step {await pg.evaluate("window.__done")})')
    skip = ('ERR_FAILED', 'supabase', 'missing file: https://')
    found += [x for x in await pg.evaluate('window.__bugs') if not any(s in x for s in skip)]
    await b.close()

# ---- signing in: every kind of save, with slow pictures and with a slow cloud (a pretend one, nothing real is touched)
SAVE = '{"v":5,"started":true,"name":"%s","starter":3,"flags":{"mom":1,"introDone":1,"lab":1,"tut":1},"shiny":{},"party":[%s],"box":[],"items":{"cap":5},"money":150,"map":"town","x":11,"y":9,"dir":2,"rest":{"map":"home","x":4,"y":4},"seen":{},"caught":{},"uid":2,"editAt":%d,"syncedAt":%d}'
MON = '{"uid":1,"sid":3,"lvl":9,"xp":0,"hp":10}'
CLOUD = """window.__up=[];window.supabase={createClient(){const q=()=>({select(){return this},eq(){return this},async maybeSingle(){await new Promise(r=>setTimeout(r,%d));return{data:%s}},async upsert(r){window.__up.push(r.data&&r.data.name);return{}}});
return{from:q,rpc:async()=>({}),auth:{onAuthStateChange(f){setTimeout(()=>f('SIGNED_IN',{user:{id:'u1',is_anonymous:true}}),50)},getSession:async()=>({data:{session:{}}}),signInAnonymously:async()=>({})}}}};"""
async def signin(pw, port, found, notes):
    b = await pw.chromium.launch(args=['--mute-audio'])
    now = 1790000000000
    cloud = '{data:' + SAVE % ('Cloud', MON, now, now) + ',updated_at:"2026-09-21T14:13:20Z"}'
    here = lambda edit, sync: SAVE % ('Here', MON, edit, sync)
    CASES = [  # name, cloud save, this device's save, who should be playing afterwards
        ('new player', 'null', None, ''), ('new device', cloud, None, 'Cloud'), ('first time online', 'null', here(now, 0), 'Here'),
        ('same save', cloud, here(now, now), 'Here'), ('cloud is newer', cloud, here(now - 9e6, now - 9e6), 'Cloud'), ('both changed', cloud, here(now, now - 9e6), 'ask')]
    n = 0
    for slow in ('pictures', 'cloud', 'nothing'):
        for name, c, local, want in CASES:
            n += 1; w = f'{name}, slow {slow}'
            ctx = await b.new_context(); pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
            await pg.add_init_script(CLOUD % (1500 if slow == 'cloud' else 0, c) + (f"if(!localStorage.getItem('galewild_save'))localStorage.setItem('galewild_save',{local!r});" if local else ''))
            async def net(r, *, slow=slow):
                if not r.request.url.startswith(f'http://127.0.0.1:{port}/'): return await r.abort()
                if slow == 'pictures' and 'wildkin.webp' in r.request.url: await asyncio.sleep(5)  # the game starts when this one is in
                try: await r.continue_()
                except Exception: pass
            await pg.route('**/*', net)
            await pg.goto(f'http://127.0.0.1:{port}/?debug', wait_until='commit')
            try:
                await pg.wait_for_function('window.__gale&&window.__gale.S', timeout=25000); await pg.wait_for_timeout(3500)
                who, mode, ready, ask = await pg.evaluate("window.__gale.ev('[S.name,mode,cloudReady,!!document.querySelector(\"[data-keep]\")]')")
                if want == 'ask':
                    if not ask: found.append(f'signin: didn\'t ask which save to keep ({w})')
                elif who != want: found.append(f'signin: playing as "{who}", should be "{want}" ({w})')
                elif not ready: found.append(f'signin: cloud saving never started ({w})')
            except Exception as e: found.append(f'signin: the page never finished loading ({w}) {str(e)[:120]}')
            found += [f'error: {e} (signin: {w})' for e in errs]
            await pg.unroute_all(behavior='ignoreErrors'); await ctx.close()
    notes.append(f'signin: {n} ways to sign in'); await b.close()

async def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Quiet)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    jobs = [(p, SEED + i * 1000, i) for p in args for i in range({'battles': 2, 'walk': 2, 'story': 4}.get(p, 1))]
    found, notes, gate = [], [], asyncio.Semaphore(WORKERS)
    async with async_playwright() as pw:
        async def go(p, s, i):
            async with gate: await (signin(pw, srv.server_port, found, notes) if p == 'signin' else one(pw, srv.server_port, p, s, i, found, notes))
        await asyncio.gather(*(go(*j) for j in jobs))
    print('Galewild bug finder, seed', SEED); [print(' ', n) for n in notes]
    import re
    groups = collections.OrderedDict()
    for f in found:
        k = re.sub(r'[\[{].*$', '', f); k = re.sub(r'fainted \w+', 'fainted X', k); k = re.sub(r'\d+', '#', k) if not k.startswith(('data', 'map', 'art', 'missing')) else k
        groups.setdefault(k, []).append(f)
    for k, v in sorted(groups.items(), key=lambda x: -len(x[1])): print(f'  x{len(v):<4} {v[0][:900 if "--trail" in sys.argv else 260]}')
    print(f'{len(groups)} problem(s) found.' if groups else 'No problems found.')
    sys.exit(1 if groups else 0)
asyncio.run(main())
