import re,asyncio
from playwright.sync_api import sync_playwright
s=open('/home/claude/pocket-wilds/index.html').read(); i=s.find('const TIC='); blk=s[i:s.find('};',i)]
T=dict(re.findall(r"(\w+):'((?:[^'])*)'",blk)); order='normal fire water grass electric ice fighting poison ground flying psychic bug rock ghost dragon dark steel'.split()
assert all(t in T for t in order)
star=' '.join(f"{'M' if k==0 else 'L'}{12+(10.5 if k%2==0 else 5)*__import__('math').cos(k*3.14159/8-1.5708):.2f} {12+(10.5 if k%2==0 else 5)*__import__('math').sin(k*3.14159/8-1.5708):.2f}" for k in range(16))+'Z'
cats=[f'<path fill="#fff" stroke="#fff" stroke-width="1" stroke-linejoin="round" d="{star}"/>',
 '<g fill="none" stroke="#fff" stroke-width="2.6"><circle cx="12" cy="12" r="9.6"/><circle cx="12" cy="12" r="5.2"/></g><circle cx="12" cy="12" r="1.9" fill="#fff"/>',
 '<g fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 20V5M2.8 9 7 4.5 11.2 9M17 4v15M12.8 15 17 19.5 21.2 15"/></g>']
cells=[T[t] for t in order]+cats
h='<body style="margin:0;background:transparent;color:#fff;width:640px;display:grid;grid-template-columns:repeat(5,128px)">'+''.join(f'<svg width="128" height="128" viewBox="-1 -1 26 26">{c}</svg>' for c in cells)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':640,'height':512}); g.set_content(h); g.screenshot(path='icons.png',omit_background=True); b.close()
from PIL import Image
im=Image.open('icons.png'); bg=Image.new('RGBA',im.size,'#3a5a70'); bg.alpha_composite(im.convert('RGBA')); bg.convert('RGB').save('icons_view.png')
