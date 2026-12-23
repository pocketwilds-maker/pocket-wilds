from playwright.sync_api import sync_playwright
from PIL import Image
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="768" height="768" viewBox="0 0 768 768">
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#bff5d8"/><stop offset=".55" stop-color="#6fcf9f"/><stop offset="1" stop-color="#3f9f74"/></linearGradient>
<linearGradient id="d" x1="0" x2="1"><stop offset="0" stop-color="#3f8f55"/><stop offset=".6" stop-color="#256a3d"/><stop offset="1" stop-color="#174a2a"/></linearGradient>
<linearGradient id="o" x1="0" x2="1"><stop offset="0" stop-color="#f3d27a"/><stop offset="1" stop-color="#b98527"/></linearGradient>
<clipPath id="c"><rect x="264" y="124" width="240" height="520" rx="120"/></clipPath></defs>
<circle cx="384" cy="384" r="368" fill="#ffffff"/><circle cx="384" cy="384" r="336" fill="#dff3e4"/><circle cx="384" cy="384" r="336" fill="none" stroke="#2c7a48" stroke-width="8"/>
<g transform="rotate(20 384 384)"><rect x="264" y="124" width="240" height="520" rx="120" fill="url(#d)"/>
<g clip-path="url(#c)"><rect x="264" y="124" width="240" height="262" fill="url(#g)"/>
<path d="M300 330c10-70 60-120 120-118 44 2 58 44 30 62-26 16-52-6-40-28" fill="none" stroke="#eafff3" stroke-width="16" stroke-linecap="round"/>
<path d="M330 350c26-34 70-42 112-30M330 200c22-24 56-36 90-30" fill="none" stroke="#eafff3" stroke-width="11" stroke-linecap="round" opacity=".8"/>
<path d="M316 520c40 34 92 30 128-14M340 572c30 16 62 14 88-6" fill="none" stroke="#8fd09a" stroke-width="13" stroke-linecap="round"/>
<rect x="264" y="358" width="240" height="56" fill="url(#o)"/><path d="M264 358h240M264 414h240" stroke="#7a5312" stroke-width="7"/>
<rect x="288" y="150" width="26" height="180" rx="13" fill="#fff" opacity=".45"/></g>
<rect x="264" y="124" width="240" height="520" rx="120" fill="none" stroke="#123a22" stroke-width="13"/>
<path d="M384 334l50 52-50 52-50-52z" fill="url(#o)" stroke="#7a5312" stroke-width="8" stroke-linejoin="round"/><path d="M384 362c18 14 20 32 0 50-20-18-18-36 0-50z" fill="#2f8a4f"/></g></svg>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':768,'height':768}); g.set_content('<body style="margin:0;background:transparent">'+svg); g.screenshot(path='court.png',omit_background=True); b.close()
import os; os.makedirs('/mnt/user-data/outputs/galewild-court',exist_ok=True); Image.open('court.png').save('/mnt/user-data/outputs/galewild-court/hall.png')
v=Image.new('RGB',(1200,768),'#6aa05c'); c=Image.open('court.png').convert('RGBA'); v.paste(c,(0,0),c); k=Image.open('/home/claude/pocket-wilds/sprites/capsules/cap.png').convert('RGBA').resize((420,420),0); v.paste(k,(775,170),k); v.save('courtv.png')
