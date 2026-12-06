#!/usr/bin/env python3
"""Writes ko/index.html (Korean-default copy of index.html) for search engines.

Run after every change to index.html:  python3 scripts/build-ko.py
Both pages carry both languages; only the default language, <head> and asset paths differ.
"""
import os, re
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
U = 'https://brianshin2004-cpu.github.io/djentforge-site/'
s = open(os.path.join(root, 'index.html'), encoding='utf-8').read()

s = s.replace('<html lang="en" data-lang="en">', '<html lang="ko" data-lang="ko" data-default="ko">', 1)
s = re.sub(r'<title>.*?</title>', '<title>DjentForge — 무료 젠트 기타 앰프 플러그인 (Mac VST3 · AU)</title>', s, count=1)
s = re.sub(r'<meta name="description" content="[^"]*">',
           '<meta name="description" content="DjentForge는 젠트·모던 메탈을 위한 기타 앰프 플러그인입니다. 노이즈 게이트, 페달, 3가지 앰프 엔진, 실측 V30 4x12 캐비닛, 듀얼 IR 로더, 이펙트. Mac용 VST3 · AU · 단독 실행. 베타 테스트는 2026년 12월 27일까지 무료.">', s, count=1)
s = s.replace(f'<meta property="og:url" content="{U}">', f'<meta property="og:url" content="{U}ko/">', 1)
s = s.replace(f'<link rel="canonical" href="{U}">', f'<link rel="canonical" href="{U}ko/">', 1)
s = s.replace('<meta property="og:title" content="DjentForge — Free Djent Amp Sim Plugin for Mac">',
              '<meta property="og:title" content="DjentForge — 무료 젠트 기타 앰프 플러그인">', 1)
# assets are one folder up
for a in ('src="assets/', 'href="assets/', 'href="styles.css', 'src="main.js', 'href="downloads/', 'href="notes/'):
    s = s.replace(a, a.replace('="', '="../'))
os.makedirs(os.path.join(root, 'ko'), exist_ok=True)
open(os.path.join(root, 'ko', 'index.html'), 'w', encoding='utf-8').write(s)
print('wrote ko/index.html')
